from BE import utils
def test_safe_name():
    assert utils.safe_repo_name("https://github.com/user/repo.git") == "repo"
