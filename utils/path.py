import os

def get_project_root():
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def asset_path(*paths):
    return os.path.join(get_project_root(), "assets", *paths)

def data_path(*paths):
    return os.path.join(get_project_root(), "data", *paths)