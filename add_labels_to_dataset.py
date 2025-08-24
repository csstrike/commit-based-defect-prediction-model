# This snippet will be used to add feature/label 'is_buggy' for analysis

import pandas as pd
from pydriller import Repository

df = pd.read_csv('repo_commits_data.csv')

existing_hashes = set(df['commit_hash'])
# Add path of cloned repo which is saved in your local system in repo_path variable
repo_path = 'cloned_repo_path_local'
bug_keywords = ['fix', 'bug', 'patch', 'resolve', 'issue','resolved']
buggy_commits = set()

for commit in Repository(repo_path).traverse_commits():
    msg = commit.msg.lower()
    if any(word in msg for word in bug_keywords):
        for parent in commit.parents:
            if parent in existing_hashes:
                buggy_commits.add(parent)

df['is_buggy'] = df['commit_hash'].apply(lambda x: 1 if x in buggy_commits else 0)
df.to_csv("commit_features_labeled.csv", index=False)

print("Labeled dataset saved as 'commit_features_labeled.csv'")
