
"""Main entry point for the Agentic AI Engineering Copilot."""

from src.core.config import settings


def main() -> None:
    """Start the application."""

    print("=" * 60)
    print(settings.app_name.upper().center(60))
    print("=" * 60)

    print(f"Version: {settings.app_version}")
    print(f"Environment: {settings.environment}")
    print(f"Debug mode: {settings.debug}")

    print("\nEngineering domains:")
    print("- Embedded")
    print("- Automotive")
    print("- Robotics")
    print("- Industrial")

    print("\nStatus: Ready for development")


if __name__ == "__main__":
    main()
