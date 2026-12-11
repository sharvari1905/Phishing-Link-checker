from App.feature import extract_features


def main():
    url = "https://example.com/login"

    result = extract_features(url)

    print("\n===== URL FEATURE EXTRACTION =====")
    print("URL:", url)
    print("\nExtracted Features:")

    for key, value in result.items():
        print(f"{key}: {value}")

    print("\n===== TEST COMPLETED =====")


if __name__ == "__main__":
    main()