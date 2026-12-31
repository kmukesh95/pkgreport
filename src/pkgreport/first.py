import httpx

PYPI_URL = "https://pypi.org"
TIMEOUT_SECONDS = 10


def latest_version(name: str) -> str | None:
    response = httpx.get(f"{PYPI_URL}/pypi/{name}/json", timeout=TIMEOUT_SECONDS)
    if response.status_code == 404:
        return None
    response.raise_for_status()
    return response.json()["info"]["version"]


def main() -> None:
    names = ["httpx", "wrong-package-123", "pytest"]
    versions = {name: latest_version(name) for name in names}
    missing = [name for name, version in versions.items() if version is None]

    for name, version in versions.items():
        if version is not None:
            print(f"{name}: {version}")

    total = len(versions)
    print(f"Not found: {missing}")
    print(f"Total: {total}, Found: {total - len(missing)}, Missing: {len(missing)}")


if __name__ == "__main__":
    main()