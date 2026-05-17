import os

folders = [
    "src/pages",
    "src/components",
    "src/services",
    "src/hooks",
    "src/utils"
]

files = [
    "src/pages/LoginPage.jsx",
    "src/pages/UploadPage.jsx",
    "src/pages/DashboardPage.jsx",

    "src/components/Navbar.jsx",
    "src/components/MapView.jsx",
    "src/components/DetectionResult.jsx",

    "src/services/api.js",

    "src/hooks/useAuth.js",

    "src/App.jsx",
    "src/main.jsx"
]


def create_structure():

    for folder in folders:
        os.makedirs(folder, exist_ok=True)
        print(f"Created folder: {folder}")

    for file in files:

        if not os.path.exists(file):

            with open(file, "w") as f:
                pass

            print(f"Created file: {file}")

        else:
            print(f"Already exists: {file}")


if __name__ == "__main__":

    create_structure()

    print("\nFrontend structure created successfully.")