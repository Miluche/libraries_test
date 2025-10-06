import requests
import os
import hashlib
from urllib.parse import urlparse

def get_file_hash(content):
    """Generate a unique hash for file content to detect duplicates."""
    return hashlib.sha256(content).hexdigest()

def main():
    print("🌍 Welcome to the Ubuntu Image Fetcher (Enhanced Edition)")
    print("Now supports multiple URLs, safe downloads, and duplicate prevention!\n")
    
    # Get multiple URLs from user
    urls_input = input("Enter one or more image URLs (separated by commas or spaces): ")
    urls = [u.strip() for u in urls_input.replace(',', ' ').split() if u.strip()]
    
    if not urls:
        print("✗ No valid URLs entered.")
        return
    
    # Create directory for downloads
    os.makedirs("Fetched_Images", exist_ok=True)
    
    # Track previously downloaded hashes to avoid duplicates
    downloaded_hashes = set()
    
    for url in urls:
        print(f"\nFetching: {url}")
        try:
            # Fetch the image safely with headers
            headers = {
                "User-Agent": "UbuntuImageFetcher/1.0 (Educational Tool)",
                "Accept": "image/*"
            }
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            # --- Precaution 1: Check Content-Type header ---
            content_type = response.headers.get("Content-Type", "")
            if not content_type.startswith("image/"):
                print(f"⚠️ Skipped (Not an image): {content_type}")
                continue
            
            # --- Precaution 2: Verify content length ---
            content_length = int(response.headers.get("Content-Length", 0))
            if content_length > 5_000_000:  # limit to ~5 MB
                print("⚠️ Skipped (File too large)")
                continue
            
            # --- Prevent duplicates ---
            file_hash = get_file_hash(response.content)
            if file_hash in downloaded_hashes:
                print("⚠️ Skipped (Duplicate image detected)")
                continue
            downloaded_hashes.add(file_hash)
            
            # Extract filename
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path) or "downloaded_image.jpg"
            filepath = os.path.join("Fetched_Images", filename)
            
            # Save image
            with open(filepath, 'wb') as f:
                f.write(response.content)
            
            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Saved to: {filepath}")
            
        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error: {e}")
        except Exception as e:
            print(f"✗ Unexpected error: {e}")
    
    print("\n✅ All downloads processed. Stay secure and mindful online.")

if __name__ == "__main__":
    main()
