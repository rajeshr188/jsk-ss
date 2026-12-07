"""Synthetic capacity workload; invoked only by the network-isolated lab."""
from decimal import Decimal
import hashlib
from io import BytesIO, StringIO
import json
import os
from pathlib import Path
import sys
import time
import uuid
from urllib.parse import urlsplit


def synthetic_target_allowed(environ, marker):
    """A second topology is opt-in and carries a per-run disposable marker."""
    parsed = urlsplit(environ.get('DATABASE_URL', ''))
    if environ.get('JSK_CAPACITY_THREE_CONTAINER'):
        token = environ['JSK_CAPACITY_THREE_CONTAINER']
        return (len(token) >= 32 and marker.get('synthetic') is True
            and marker.get('token') == token and parsed.hostname == 'postgres'
            and parsed.username == 'jsk_app' and parsed.port == 5432
            and parsed.path == '/jsk_savings'
            and environ.get('EMAIL_BACKEND') == 'django.core.mail.backends.locmem.EmailBackend'
            and environ.get('PAYMENT_GATEWAY') == 'mock'
            and environ.get('MEDIA_STORAGE_BACKEND') == 'filesystem'
            and not any(environ.get(key) for key in ('RAZORPAY_KEY_SECRET','R2_SECRET_ACCESS_KEY','EMAIL_HOST_PASSWORD')))
    return (Path('/capacity').is_dir() and parsed.hostname == '127.0.0.1'
        and parsed.username == 'jsk_app' and parsed.path == '/jsk_capacity')


def main():
    marker = {}
    if os.environ.get('JSK_CAPACITY_THREE_CONTAINER'):
        marker = json.loads(Path('/tmp/jsk-capacity.json').read_text())
    if (sys.argv[1:] not in [['seed'], ['snapshot'], ['jobs'], ['financial-tests'], ['image'], ['media-summary']]
            or not synthetic_target_allowed(os.environ, marker)):
        raise RuntimeError('Only the synthetic local capacity lab is supported')
    sys.path.insert(0, '/app')
    import django
    django.setup()
    from django.apps import apps
    from django.conf import settings
    from django.core.management import call_command
    from django.db import connection
    from schemes.models import Customer, SchemeAccount, SchemeRate, Contribution
    if (settings.EMAIL_BACKEND != 'django.core.mail.backends.locmem.EmailBackend'
            or settings.PAYMENT_GATEWAY != 'mock' or settings.RAZORPAY_KEY_SECRET):
        raise RuntimeError('Live external credentials and email are forbidden')
    action = sys.argv[1]
    result = {}
    if action == 'seed':
        call_command('migrate', interactive=False, verbosity=0)
        from django.contrib.auth import get_user_model
        from django.utils import timezone
        from allauth.account.models import EmailAddress
        from django.test import Client
        from django.urls import reverse
        from schemes.models import SchemePlan, SchemePlanOffering, MetalGrade
        from schemes.services import create_customer, enroll_customer, record_in_store_cash_contribution, publish_scheme_rate
        owner = get_user_model().objects.create_user(username='capacity-owner', role='OWNER',
            email='owner@example.invalid',password='synthetic-only-password')
        if marker:
            # Isolated fixture only: permits the existing CMS upload form.
            owner.is_staff = owner.is_superuser = True
            owner.save(update_fields=['is_staff','is_superuser'])
        customer = create_customer(full_name='Synthetic capacity customer',email='customer@example.invalid',
            mobile_number='9000000001',address='Synthetic fixture',password='synthetic-only-password')
        EmailAddress.objects.create(user=customer.user,email=customer.email,verified=True,primary=True)
        plan = SchemePlan.objects.create(name='Synthetic capacity plan',code='CAPACITY-ONLY',
            amount_rule='VARIABLE',frequency_rule='FLEXIBLE',minimum_contribution=Decimal('150'),
            maximum_contribution=Decimal('100000'),active=True,publicly_listed=True)
        accounts = []
        for code,price in (('GOLD_22K_916','10000'),('SILVER_999','100')):
            grade = MetalGrade.objects.get(code=code)
            SchemePlanOffering.objects.create(plan=plan,metal_grade=grade,active=True)
            publish_scheme_rate(metal_grade=grade,rate_per_gram=Decimal(price),published_by=owner)
            accounts.append(enroll_customer(customer=customer,plan=plan,metal_grade=grade,
                start_date=timezone.localdate(),performed_by=owner,reason='Synthetic capacity fixture'))
        account = accounts[0]
        rate = SchemeRate.objects.get(metal_grade=account.metal_grade)
        for index in range(14):
            extra = create_customer(full_name=f'Synthetic capacity customer {index}',
                email=f'capacity-{index}@example.invalid', mobile_number=f'900000{index:04d}',
                address='Synthetic capacity fixture', password='synthetic-only-password')
            if index < 12:
                enroll_customer(customer=extra, plan=account.plan, metal_grade=account.metal_grade,
                    start_date=account.start_date, performed_by=owner, reason='Synthetic capacity fixture')
        for index in range(33):
            record_in_store_cash_contribution(scheme_account=account, amount=Decimal('500'),
                expected_scheme_rate_id=rate.pk, received_by=owner, idempotency_key=uuid.uuid4(),
                notes='Synthetic receipt: no money received', audit_reason='Synthetic capacity fixture')
        def cookie(user):
            client = Client()
            client.force_login(user)
            return 'sessionid=' + client.cookies['sessionid'].value
        result = {'customers':Customer.objects.count(), 'agreements':SchemeAccount.objects.count(),
            'contributions':Contribution.objects.count(), 'owner_cookie':cookie(owner),
            'customer_cookie':cookie(customer.user),
            'owner_paths':[reverse('schemes:owner_today'),reverse('schemes:contribution_list'),
                reverse('schemes:customer_list'),reverse('schemes:exception_queue')],
            'customer_paths':[reverse('schemes:my_schemes'),reverse('schemes:customer_documents'),
                reverse('schemes:scheme_statement',args=[account.scheme_number])]}
    elif action == 'snapshot':
        for model in apps.get_app_config('schemes').get_models():
            # HTTP funnel observations/operational projections are not financial source rows.
            if model.__name__ in {'PublicFunnelDailyCount'}:
                continue
            values = list(model.objects.order_by('pk').values())
            result[model._meta.label] = {'rows':len(values),
                'sha256':hashlib.sha256(json.dumps(values,default=str,sort_keys=True).encode()).hexdigest()}
    elif action == 'jobs':
        for command in ('check_financial_exceptions','check_graded_metal_rates',
                'check_in_store_cash_contributions','check_plan_configurations','check_plan_agreements',
                'check_inr_principal','check_scheme_closures','check_benefit_reapplications'):
            output = StringIO()
            try:
                call_command(command, stdout=output)
            except Exception:
                print(output.getvalue(),flush=True)
                raise
            result[command] = output.getvalue().strip()
        output = StringIO()
        call_command('send_scheme_reminders', apply=True, stdout=output)
        result['reminders'] = output.getvalue().strip()
    elif action == 'media-summary':
        from wagtail.images import get_image_model
        images = get_image_model().objects.filter(title='Synthetic capacity upload')
        result = {'images': images.count(), 'renditions': sum(image.renditions.count() for image in images),
            'dimensions': [[image.width,image.height] for image in images]}
    elif action == 'image':
        from PIL import Image
        from django.core.files.images import ImageFile
        from wagtail.images import get_image_model
        settings.MEDIA_ROOT = '/app/media'
        stream = BytesIO()
        Image.new('RGB',(4000,3000),color=(180,140,70)).save(stream,format='JPEG')
        stream.seek(0)
        started = time.monotonic()
        image = get_image_model().objects.create(title='Synthetic capacity image',
            file=ImageFile(stream,name='synthetic-capacity.jpg'))
        rendition = image.get_rendition('fill-800x600')
        result = {'source_pixels':4000*3000,'rendition':[rendition.width,rendition.height],
            'seconds':round(time.monotonic()-started,3)}
        image.delete()
    else:
        from django.test.runner import DiscoverRunner
        # Normal hashing, real transactions/locks and all original assertions.
        # Only the external payment API/time are mocked by the established tests.
        settings.DATABASES['default'].setdefault('TEST', {})['NAME'] = 'test_jsk_capacity'
        labels = ['schemes.tests.test_builder_activation.BuilderActivationTests',
            'schemes.tests.test_benefit_replacement_integration.BenefitReplacementTransactionTests']
        started = time.monotonic()
        class MeasuredRunner(DiscoverRunner):
            def run_suite(self, suite, **kwargs):
                result = super().run_suite(suite, **kwargs)
                self.executed_cases = result.testsRun
                return result
        runner = MeasuredRunner(verbosity=1,interactive=False)
        failures = runner.run_tests(labels)
        if failures:
            raise AssertionError('Financial activation/concurrency regression failed')
        result = {'test_cases':runner.executed_cases,
            'labels':labels, 'failures':failures,'seconds':round(time.monotonic()-started,3)}
    connection.close()
    print('CAPACITY_RESULT=' + json.dumps(result,sort_keys=True),flush=True)


if __name__ == '__main__':
    main()
