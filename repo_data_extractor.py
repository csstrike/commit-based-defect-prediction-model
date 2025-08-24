from datetime import datetime

from pydriller import Repository
import pandas as pd

# repo for which bug prediction model needs to be done
repo_url = 'https://github.com/apache/commons-lang'
repo_commit_data = []

for commit in Repository(repo_url,since=datetime(2023,1,1)).traverse_commits():
    lines_added = sum([mod.added_lines for mod in commit.modified_files])
    lines_deleted = sum([mod.deleted_lines for mod in commit.modified_files])
    num_files_changed = len(commit.modified_files)
    is_merge = 1 if len(commit.parents) > 1 else 0
    has_fix_keyword = 1 if any(kw in commit.msg.lower() for kw in ['fix', 'bug', 'issue']) else 0

    repo_commit_data.append({
        "commit_hash": commit.hash,
        "author": commit.author.name,
        "date": commit.author_date,
        "message": commit.msg,
        "lines_added": lines_added,
        "lines_deleted": lines_deleted,
        "num_files_changed": num_files_changed,
        "is_merge": is_merge,
        "has_fix_keyword": has_fix_keyword
    })

repo_commit_df = pd.DataFrame(repo_commit_data)
repo_commit_df.to_csv('repo_commits_data.csv', index=False)

