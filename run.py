# CLI runner with optional --use-llm and --use-tree options
import sys, os, argparse
from BE import utils
def main():
    p = argparse.ArgumentParser(description="Run Codebase Genius pipeline")
    p.add_argument('repo', help="Git repo URL")
    p.add_argument('--outdir', default='/tmp/outputs', help="Output directory")
    p.add_argument('--use-llm', action='store_true', help="Use OpenAI to summarize README and files (requires OPENAI_API_KEY)")
    p.add_argument('--use-tree', action='store_true', help="Try to use tree-sitter for parsing (if available and configured)")
    args = p.parse_args()
    url = args.repo
    outdir = args.outdir
    repo_name = utils.safe_repo_name(url)
    tmp = os.path.join('/tmp', repo_name)
    print("Cloning...", url)
    r = utils.clone_repo(url, tmp)
    if not r.get('ok'):
        print("Clone failed:", r.get('error')); sys.exit(2)
    print("Building file tree...")
    tree = utils.build_file_tree(tmp, max_depth=4)
    use_llm = args.use_llm
    llm_file_blurbs = {}
    if use_llm:
        try:
            from BE import llm_helper as lh
            print("Summarizing README with LLM...")
            summary = utils.summarize_readme(tmp, use_llm=True, llm_func=lh.summarize_text)
        except Exception as e:
            print("LLM summarizer failed or not configured:", e)
            use_llm = False
            summary = utils.summarize_readme(tmp, use_llm=False, llm_func=None)
    else:
        summary = utils.summarize_readme(tmp, use_llm=False, llm_func=None)
    print("Analyzing code... (tree-sitter=" + str(args.use_tree) + ")")
    analysis = utils.analyze_code(tmp, use_tree_sitter=args.use_tree)
    # If llm enabled, attempt to produce per-file blurbs (best-effort)
    if use_llm:
        try:
            from BE import llm_helper as lh
            for mod in list(analysis.keys())[:30]:
                try:
                    fpath = os.path.join(tmp, mod)
                    text = open(fpath, 'r', errors='ignore').read()[:2000]
                    bl = lh.short_blurb(text)
                    llm_file_blurbs[mod] = bl
                except Exception as e:
                    llm_file_blurbs[mod] = "LLM blurb unavailable: " + str(e)
        except Exception as e:
            print("LLM per-file blurbs failed:", e)
    print("Generating mermaid diagram...")
    mermaid = utils.generate_mermaid_ccg(analysis)
    final_path = os.path.join(outdir, repo_name, "docs.md")
    print("Generating markdown to", final_path)
    res = utils.generate_markdown(final_path, repo_name, summary, tree, analysis, mermaid, llm_file_blurbs or None)
    if res.get('ok'):
        print("Done! Documentation at:", res.get('path'))
    else:
        print("Failed to generate docs:", res)
if __name__ == '__main__':
    main()
