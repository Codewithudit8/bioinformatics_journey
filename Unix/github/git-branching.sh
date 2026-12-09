echo "starting new branch"
git branch testing 
echo "switching to the branch"
git checkout testing
echo "adding the changes"
echo "i am compbio student ">> readme.txt
git add -A
echo "adding a commit message"
 git commit -m "i have added commit message"
echo "switching to older branch"
 git checkout master
git merge testing
echo "creating conflict"
nano conflict.txt
git add -f conflict.txt
echo "creating conflict and merging"
git checkout -b conflict-branch
echo "conflict is there" >> conflict.txt
git add -A
git commit -m "ok"
git checkout master
git merge conflict-branch
