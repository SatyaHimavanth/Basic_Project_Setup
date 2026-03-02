from config import settings

def main():
    print("App Name:", settings.app_name)
    print("Debug Mode:", settings.debug)
    print("Database URL:", settings.database_url)


if __name__ == "__main__":
    main()