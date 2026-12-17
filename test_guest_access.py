import os
import unittest


os.environ['DISEASE_MODEL_PRELOAD'] = '0'
os.environ['MARKET_PRICE_HISTORY_BACKGROUND_SYNC'] = '0'

from app import app


class GuestAccessTests(unittest.TestCase):
    def setUp(self):
        app.config.update(TESTING=True)
        self.client = app.test_client()

    def test_guest_sees_feature_catalogue_and_auth_gate(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
        self.assertIn(b'data-route="crops"', response.data)
        self.assertIn(b'data-route="disease"', response.data)
        self.assertIn(b'id="languageWelcome"', response.data)
        self.assertIn(b'data-language-choice="en"', response.data)
        self.assertIn(b'data-language-choice="hi"', response.data)
        self.assertIn(b'data-language-choice="mr"', response.data)
        self.assertIn(b'id="registrationGate"', response.data)
        self.assertIn(b'/auth?mode=register', response.data)

    def test_auth_page_is_opened_only_when_requested(self):
        response = self.client.get('/auth?mode=register')

        self.assertEqual(response.status_code, 200)
        self.assertIn(b'id="loginForm"', response.data)
        self.assertIn(b'id="registerForm"', response.data)

    def test_authenticated_farmer_keeps_a_permanent_session(self):
        with self.client.session_transaction() as farmer_session:
            farmer_session['user_id'] = 7
            farmer_session['user'] = 'Test Farmer'
            farmer_session['role'] = 'user'
            farmer_session['language'] = 'en'
            farmer_session.permanent = True

        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Test Farmer', response.data)
        self.assertIn('Expires=', response.headers.get('Set-Cookie', ''))

    def test_manual_logout_clears_the_farmer_session(self):
        with self.client.session_transaction() as farmer_session:
            farmer_session['user'] = 'Test Farmer'
            farmer_session['role'] = 'user'
            farmer_session.permanent = True

        response = self.client.get('/logout', follow_redirects=True)

        self.assertEqual(response.status_code, 200)
        self.assertIn(b'id="registrationGate"', response.data)
        with self.client.session_transaction() as farmer_session:
            self.assertNotIn('user', farmer_session)
            self.assertNotIn('role', farmer_session)


if __name__ == '__main__':
    unittest.main()
