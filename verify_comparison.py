from app import app, process_url
from unittest.mock import patch
import unittest

class TestComparison(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    @patch('app.get_trustpilot_reviews')
    @patch('app.get_apple_store_reviews')
    @patch('app.predict_sentiment_with_confidence')
    @patch('app.detect_multiple_aspects')
    def test_analyze_route(self, mock_aspects, mock_predict, mock_apple, mock_trustpilot):
        # Mocking return values
        mock_trustpilot.return_value = ["Great product!", "Bad service."]
        mock_apple.return_value = ["Awesome app!", "Crashing."]
        
        mock_predict.side_effect = [
            ("POSITIVE", 5, 0.9), ("NEGATIVE", 1, 0.8), # For Trustpilot
            ("POSITIVE", 5, 0.95), ("NEGATIVE", 2, 0.7) # For Apple
        ]
        mock_aspects.return_value = ["usability"]

        # Simulate form submission
        response = self.app.post('/analyze', data={
            'url1': 'https://www.trustpilot.com/review/example.com',
            'url2': 'https://apps.apple.com/us/app/example/id123456'
        })

        self.assertEqual(response.status_code, 200)
        content = response.data.decode('utf-8')
        
        # Check if comparison page elements are present
        self.assertIn("Comparison Analysis", content)
        self.assertIn("Product 1 (Trustpilot)", content)
        self.assertIn("Product 2 (Apple App Store)", content)
        self.assertIn("WINNER", content)
        
        print("Comparison test passed!")

if __name__ == '__main__':
    unittest.main()
