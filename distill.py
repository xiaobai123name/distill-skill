#!/usr/bin/env python3
"""
Distill Skill - 整理对话中的有价值内容
"""

import os
import json
from datetime import datetime
from pathlib import Path

class DistillSkill:
    def __init__(self, base_path="D:/my_share/skills/my-knowledge"):
        self.base_path = Path(base_path)
        self.config = self.load_config()

    def load_config(self):
        """加载配置文件"""
        config_path = self.base_path / ".distill" / "config.json"
        if config_path.exists():
            with open(config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}

    def analyze_conversation(self, conversation_text):
        """分析对话内容，识别技术知识、方法论、最佳实践"""
        analysis = {
            "tech": [],
            "methodology": [],
            "practices": []
        }

        # 这里是分析逻辑的占位符
        # 实际使用时，Claude 会根据对话内容填充

        return analysis

    def create_tech_doc(self, topic, content, filename=None):
        """创建技术文档"""
        if filename is None:
            filename = f"{topic.lower().replace(' ', '-')}.md"

        tech_dir = self.base_path / self.config["paths"]["tech"] / topic
        tech_dir.mkdir(parents=True, exist_ok=True)

        doc_path = tech_dir / filename

        # 使用模板
        template_path = self.base_path / "templates" / "tech.md"
        with open(template_path, 'r', encoding='utf-8') as f:
            template = f.read()

        # 填充内容
        doc_content = template.replace("{TITLE}", content.get("title", topic))
        doc_content = doc_content.replace("{CONCEPTS}", content.get("concepts", ""))
        doc_content = doc_content.replace("{COMMANDS}", content.get("commands", ""))
        doc_content = doc_content.replace("{EXAMPLES}", content.get("examples", ""))
        doc_content = doc_content.replace("{FAQ}", content.get("faq", ""))
        doc_content = doc_content.replace("{REFERENCES}", content.get("references", ""))

        with open(doc_path, 'w', encoding='utf-8') as f:
            f.write(doc_content)

        return doc_path

    def create_methodology_doc(self, name, content):
        """创建方法论文档"""
        filename = f"{name.lower().replace(' ', '-')}.md"
        method_dir = self.base_path / self.config["paths"]["methodology"]
        method_dir.mkdir(parents=True, exist_ok=True)

        doc_path = method_dir / filename

        template_path = self.base_path / "templates" / "methodology.md"
        with open(template_path, 'r', encoding='utf-8') as f:
            template = f.read()

        doc_content = template.replace("{TITLE}", content.get("title", name))
        doc_content = doc_content.replace("{CORE_IDEA}", content.get("core_idea", ""))
        doc_content = doc_content.replace("{WORKFLOW}", content.get("workflow", ""))
        doc_content = doc_content.replace("{WHY_EFFECTIVE}", content.get("why_effective", ""))
        doc_content = doc_content.replace("{SCENARIOS}", content.get("scenarios", ""))
        doc_content = doc_content.replace("{EXAMPLES}", content.get("examples", ""))
        doc_content = doc_content.replace("{NOTES}", content.get("notes", ""))

        with open(doc_path, 'w', encoding='utf-8') as f:
            f.write(doc_content)

        return doc_path

    def create_practices_doc(self, name, content):
        """创建最佳实践文档"""
        filename = f"{name.lower().replace(' ', '-')}.md"
        practices_dir = self.base_path / self.config["paths"]["practices"]
        practices_dir.mkdir(parents=True, exist_ok=True)

        doc_path = practices_dir / filename

        template_path = self.base_path / "templates" / "practices.md"
        with open(template_path, 'r', encoding='utf-8') as f:
            template = f.read()

        doc_content = template.replace("{TITLE}", content.get("title", name))
        doc_content = doc_content.replace("{RECOMMENDED}", content.get("recommended", ""))
        doc_content = doc_content.replace("{AVOID}", content.get("avoid", ""))
        doc_content = doc_content.replace("{TIPS}", content.get("tips", ""))
        doc_content = doc_content.replace("{EXAMPLES}", content.get("examples", ""))

        with open(doc_path, 'w', encoding='utf-8') as f:
            f.write(doc_content)

        return doc_path

    def update_readme(self):
        """更新 README.md 索引"""
        readme_path = self.base_path / "README.md"

        # 扫描所有文档
        tech_docs = self.scan_directory("tech")
        method_docs = self.scan_directory("methodology")
        practice_docs = self.scan_directory("practices")

        # 生成索引
        tech_index = self.generate_index(tech_docs, "tech")
        method_index = self.generate_index(method_docs, "methodology")
        practice_index = self.generate_index(practice_docs, "practices")

        # 读取模板
        with open(readme_path, 'r', encoding='utf-8') as f:
            readme_content = f.read()

        # 替换占位符
        readme_content = readme_content.replace("{DATE}", datetime.now().strftime("%Y-%m-%d"))
        readme_content = readme_content.replace("{TECH_INDEX}", tech_index)
        readme_content = readme_content.replace("{METHODOLOGY_INDEX}", method_index)
        readme_content = readme_content.replace("{PRACTICES_INDEX}", practice_index)
        readme_content = readme_content.replace("{TECH_COUNT}", str(len(tech_docs)))
        readme_content = readme_content.replace("{METHOD_COUNT}", str(len(method_docs)))
        readme_content = readme_content.replace("{PRACTICE_COUNT}", str(len(practice_docs)))
        readme_content = readme_content.replace("{TOTAL_COUNT}", str(len(tech_docs) + len(method_docs) + len(practice_docs)))

        with open(readme_path, 'w', encoding='utf-8') as f:
            f.write(readme_content)

        return readme_path

    def scan_directory(self, dir_name):
        """扫描目录下的所有 markdown 文件"""
        dir_path = self.base_path / self.config["paths"][dir_name]
        docs = []

        if dir_path.exists():
            for md_file in dir_path.rglob("*.md"):
                docs.append({
                    "path": md_file.relative_to(self.base_path),
                    "name": md_file.stem,
                    "title": self.extract_title(md_file)
                })

        return docs

    def extract_title(self, file_path):
        """从 markdown 文件中提取标题"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                first_line = f.readline().strip()
                if first_line.startswith("# "):
                    return first_line[2:]
        except:
            pass
        return file_path.stem

    def generate_index(self, docs, category):
        """生成索引列表"""
        if not docs:
            return "暂无文档"

        index_lines = []

        if category == "tech":
            # 按子目录分组
            groups = {}
            for doc in docs:
                parts = doc["path"].parts
                if len(parts) > 2:
                    group = parts[1]
                    if group not in groups:
                        groups[group] = []
                    groups[group].append(doc)

            for group, group_docs in sorted(groups.items()):
                index_lines.append(f"\n### {group.capitalize()}")
                for doc in sorted(group_docs, key=lambda x: x["name"]):
                    index_lines.append(f"- [{doc['title']}]({doc['path']}) - {doc['name']}")
        else:
            for doc in sorted(docs, key=lambda x: x["name"]):
                index_lines.append(f"- [{doc['title']}]({doc['path']}) - {doc['name']}")

        return "\n".join(index_lines)

    def git_commit_and_push(self, message, auto_push=False):
        """Git 提交和推送"""
        import subprocess

        os.chdir(self.base_path)

        # git add
        subprocess.run(["git", "add", "."], check=True)

        # git commit
        subprocess.run(["git", "commit", "-m", message], check=True)

        # git push (可选)
        if auto_push:
            subprocess.run(["git", "push"], check=True)

        return True

if __name__ == "__main__":
    skill = DistillSkill()
    print("Distill Skill initialized")
    print(f"Base path: {skill.base_path}")
    print(f"Config: {skill.config}")
