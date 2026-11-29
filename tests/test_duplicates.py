from random_image.functions import list_categories, image_urls


def test_no_duplicate_entries_in_repository_files():
    for category in list_categories():
        urls = image_urls(category)
        unique_urls = set(urls)
        url_count = len(urls)
        unique_urls_count = len(unique_urls)
        duplicate_count = url_count - unique_urls_count

        assert (
            url_count == unique_urls_count
        ), f"Category {category} contains {duplicate_count} duplicates"
