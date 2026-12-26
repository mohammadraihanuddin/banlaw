# Publication Checklist for Hugging Face Hub

1. Initialize repository on Hugging Face: `huggingface-cli repo create bangladesh-civil-litigation-dataset --type dataset`
2. Clone repo and link remote: `git remote add hf https://huggingface.co/datasets/advafzal/bangladesh-civil-litigation-dataset`
3. Verify `README.md` YAML frontmatter tags:
   - `language: [bn, en]`
   - `license: cc-by-4.0`
   - `task_categories: [text-retrieval, question-answering]`
4. Commit and push: `git add . && git commit -m 'Initial commit v1.0.0' && git push hf main`
