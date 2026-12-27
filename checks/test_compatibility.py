import unittest

import django
from django.conf import settings

from unittest.mock import patch
from django.test import RequestFactory

settings.configure(ROOT_URLCONF="donate.urls", MONCASH_CLIENT_ID="fixture", MONCASH_SECRET_KEY="fixture")
django.setup()

from donate.views import donate


class DonationTests(unittest.TestCase):
    @patch("donate.views.moncashify.API")
    def test_invalid_input_never_contacts_provider(self, api):
        for form in [{}, {"amount": "x"}, {"amount": "0"}, {"amount": "-1"}]:
            with self.subTest(form=form):
                self.assertEqual(donate(RequestFactory().post("/donate/", form)).status_code, 400)
        api.assert_not_called()

    @patch("donate.views.moncashify.API")
    def test_positive_amount_redirects(self, api):
        api.return_value.payment.return_value.redirect_url = "https://example.invalid/demo"
        response = donate(RequestFactory().post("/donate/", {"amount": "25"}))
        api.return_value.payment.assert_called_once_with("Donation", 25)
        self.assertEqual(response.url, "https://example.invalid/demo")
