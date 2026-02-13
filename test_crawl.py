import unittest;
from crawl import normalize_url, get_h1_from_html, get_first_paragraph_from_html, get_urls_from_html, get_imgs_from_html, extract_page_data;

class TestCrawl(unittest.TestCase):
    def test_normalize_url_1(self):
        self.assertEqual(normalize_url("https://blog.boot.dev/path"), "blog.boot.dev/path")

    def test_normalize_url_2(self):
        self.assertEqual(normalize_url("http://blog.boot.dev/path"), "blog.boot.dev/path")

    def test_normalize_url_3(self):
        self.assertEqual(normalize_url("blog.boot.dev/path/"), "blog.boot.dev/path")

    def test_normalize_url_4(self):
        self.assertEqual(normalize_url("blog.boot.dev/path"), "blog.boot.dev/path")

    def test_get_h1_from_html_1(self):
        self.assertEqual(get_h1_from_html("<html><body><h1>Test</h1></body></html>"), "Test")

    def test_get_h1_from_html_2(self):
        self.assertEqual(get_h1_from_html("<body><h1>Test</h1></body>"), "Test")

    def test_get_h1_from_html_3(self):
        self.assertEqual(get_h1_from_html("<h1>Test</h1>"), "Test")

    def test_get_first_paragraph_from_html_1(self):
        self.assertEqual(get_first_paragraph_from_html("<html><body><h1>Test</h1><p>This is a test paragraph.</p></body></html>"), "This is a test paragraph.")

    def test_get_first_paragraph_from_html_2(self):
        self.assertEqual(get_first_paragraph_from_html("<body><h1>Test</h1><p>This is another test paragraph.</p></body>"), "This is another test paragraph.")

    def test_get_first_paragraph_from_html_3(self):
        self.assertEqual(get_first_paragraph_from_html("<h1>Test</h1><p>This is the last test paragraph.</p>"), "This is the last test paragraph.")

    def test_get_urls_from_html_1(self):
        self.assertEqual(get_urls_from_html("<a href=\"https://blog.boot.dev\">Boot.Dev</a><a href=\"http://blog.boot.dev\">Boot.Dev</a>", "https://blog.boot.dev"), ["https://blog.boot.dev"])

    def test_get_urls_from_html_2(self):
        self.assertEqual(get_urls_from_html("<a href=\"https://blog.boot.dev\">Boot.Dev</a>", "https://blog.boot.dev"), ["https://blog.boot.dev"])

    def test_get_urls_from_html_3(self):
        self.assertEqual(get_urls_from_html("<a href=\"http://blog.boot.dev\">Boot.Dev</a>", "https://blog.boot.dev"), ["https://blog.boot.dev"])

    def test_get_imgs_from_html_1(self):
        self.assertEqual(get_imgs_from_html("<img src=\"/test_logo.png\">Boot.Dev</img>", "https://blog.boot.dev"), ["https://blog.boot.dev/test_logo.png"])
 
    def test_get_imgs_from_html_2(self):
        self.assertEqual(get_imgs_from_html("<img src=\"/test_2_logo.gif\">Boot.Dev</img>", "https://blog.boot.dev"), ["https://blog.boot.dev/test_2_logo.gif"])
 
    def test_get_imgs_from_html_3(self):
        self.assertEqual(get_imgs_from_html("<img src=\"/test_3_logo.jpg\">Boot.Dev</img>", "https://blog.boot.dev"), ["https://blog.boot.dev/test_3_logo.jpg"])
 
    def test_get_imgs_from_html_4(self):
        self.assertEqual(get_imgs_from_html("<img src=\"/test_4_logo.bmp\">Boot.Dev</img>", "https://blog.boot.dev"), ["https://blog.boot.dev/test_4_logo.bmp"])

    def test_extract_page_data_basic(self):
        input_url = "https://blog.boot.dev"
        input_body = '''<html><body>
            <h1>Test Title</h1>
            <p>This is the first paragraph.</p>
            <a href="/link1">Link 1</a>
            <img src="/image1.jpg" alt="Image 1">
        </body></html>'''
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://blog.boot.dev",
            "h1": "Test Title",
            "first_paragraph": "This is the first paragraph.",
            "outgoing_links": ["https://blog.boot.dev/link1"],
            "image_urls": ["https://blog.boot.dev/image1.jpg"]
        }
        self.assertEqual(actual, expected)

if __name__ == '__main__': unittest.main()