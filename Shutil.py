import shutil

shutil.copy("main.py", "main_copy.py")
shutil.copytree("source_folder", "destination_folder")
shutil.move("old_location/file.txt", "new_location/file.txt")
shutil.rmtree("folder_to_delete")
