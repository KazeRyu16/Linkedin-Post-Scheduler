import os  # allows us to interact with operating system
import pathlib # allow us to use paths more easily
import sys # python sys

NOOTBOOK_DIR = pathlib.Path(__file__).parent  # makes the path a path object / and goes one folder up (to notebooks)
REPO_DIR = NOOTBOOK_DIR.parent   # from notebooks goes one folder more up(to SocialShare)
DJANGO_PROJECT_ROOT = REPO_DIR / "src" # goes to the root of the project (src)
DJANGO_SETTINGS_MODULES = "cfehome.settings" # allows jupyter to interact with the django settings.py

def init(verbose=False): # verbose is always false
    os.chdir(DJANGO_PROJECT_ROOT) # change working directory to the root 
    sys.path.insert(0,str(DJANGO_PROJECT_ROOT)) # sys takes the root directory to add in the the dictionary list at the first so it can be accessed
    if verbose: # if verbose is true print the statement below
        print(f"Changed working directory to: {DJANGO_PROJECT_ROOT}")
    os.environ.setdefault("DJANGO_SETTINGS_MODULE",DJANGO_SETTINGS_MODULES)
    os.environ.setdefault("INNGEST_DEV","1")

    os.environ["DJANGO_ALLOW_ASYNC_UNSAFE"] = "true"
    # os.environ.setdefault(
    #     "DATABASE_URL",
    #     "postgres://postgres:postgres@localhost:5432/postgres",
    # )
    import django
    django.setup()

