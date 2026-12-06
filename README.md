# python-
i completed my python low level journey and i have a little bit knowledge about all the things what is going to be introduced in future i will try to learn all that things

## Upload a file to GitHub from the terminal

First, make sure your file is inside a local copy of the GitHub repository you want to update. Replace `path/to/your-file` with the file's path relative to the repository, and run:

```sh
git status
git add -- "path/to/your-file"
git commit -m "Add my file"
git push -u origin HEAD
```

The `git status` command lets you check which files will be included. `git push` uploads the commit on your current branch to the repository's `origin` remote. If Git asks you to sign in, complete the prompt or use GitHub CLI by running `gh auth login`; do not put your password or access token directly in a command.

If you do not have a local copy of the repository yet, create an empty repository on GitHub, then clone it and copy your file into that folder:

```sh
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
cd YOUR-REPOSITORY
# Copy your file into this folder, then run the commands above.
```
