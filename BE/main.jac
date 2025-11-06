
// Supervisor walker now supports flags passed via arguments (if applicable)
import py_module
walker supervisor(url: str) {
    send("log", "Supervisor starting for " + url)
    let repo_safe = py_module.call("BE.utils", "safe_repo_name", [url])
    let tmp_dest = "/tmp/" + repo_safe
    let clone_res = py_module.call("BE.utils", "clone_repo", [url, tmp_dest])
    if not clone_res['ok'] {
        send("error", "Clone failed: " + clone_res.get('error', 'unknown'))
        return clone_res
    }
    let tree = py_module.call("BE.utils", "build_file_tree", [tmp_dest, 4])
    let summary = py_module.call("BE.utils", "summarize_readme", [tmp_dest, False, None])
    let analysis = py_module.call("BE.utils", "analyze_code", [tmp_dest, False])
    let mermaid = py_module.call("BE.utils", "generate_mermaid_ccg", [analysis])
    let out_path = "/tmp/outputs/" + repo_safe + "/docs.md"
    let gen = py_module.call("BE.utils", "generate_markdown", [out_path, repo_safe, summary, tree, analysis, mermaid, None])
    return gen
}
