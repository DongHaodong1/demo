import os

def Get_Dir_Path(catalog):
    Path=os.getcwd()
    return os.path.join(Path,catalog)

def Get_File_Path(catalog,filename):
    return os.path.join(Get_Dir_Path(catalog),filename)
