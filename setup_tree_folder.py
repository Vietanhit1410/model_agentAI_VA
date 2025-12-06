import os
import pathlib


def create_project_structure():
    # Tên thư mục gốc của dự án
    project_root = "my_model_agent"

    # Định nghĩa cấu trúc thư mục và file
    # Key là đường dẫn (folder/file), Value là nội dung file (nếu là file) hoặc None (nếu là folder)
    structure = {
        # --- Root Files ---
        ".env": "OPENAI_API_KEY=\nTAVILY_API_KEY=\nDATABASE_URL=postgresql://user:password@localhost/dbname\nSECRET_KEY=your_secret_key",
        "docker-compose.yml": "# Cấu hình Docker cho Ollama, PostgreSQL, và App",
        "README.md": "# AI Master Project\n\nHệ thống Hybrid AI Agent với kiến trúc RAG + Tool Use.",
        "requirements.txt": "fastapi\nuvicorn\nlangchain\nlangchain-community\nchromadb\nollama\nopenai\ntavily-python\npython-multipart\npydantic-settings\nsqlalchemy\npsycopg2-binary\npython-jose[cryptography]\npasslib[bcrypt]",

        # --- App Structure ---
        "app/__init__.py": "",
        "app/main.py": "from fastapi import FastAPI\n\napp = FastAPI(title='AI Master Gateway')\n\n@app.get('/')\ndef root():\n    return {'message': 'System is running'}",

        # API Layer
        "app/api/__init__.py": "",
        "app/api/v1/__init__.py": "",
        "app/api/v1/chat.py": "# Endpoint xử lý chat chính",
        "app/api/v1/auth.py": "# Endpoint xử lý login/oauth",
        "app/api/v1/feedback.py": "# Endpoint nhận feedback từ user",

        # Core Layer
        "app/core/__init__.py": "",
        "app/core/config.py": "# Load biến môi trường từ .env",
        "app/core/security.py": "# Xử lý JWT token và Password hashing",
        "app/core/prompts.py": "# Lưu trữ các Prompt Template",

        # Gateway Layer (Cloud)
        "app/gateway/__init__.py": "",
        "app/gateway/router.py": "# Logic phân loại Intent (GPT-4o)",
        "app/gateway/guardrails.py": "# Kiểm duyệt đầu vào an toàn",

        # Services Layer
        "app/services/__init__.py": "",

        # --- Action Layer (Tool Use) ---
        "app/services/action_layer/__init__.py": "",
        "app/services/action_layer/tool_manager.py": "# Quản lý việc gọi tool nào",

        "app/services/action_layer/global_tools/__init__.py": "",
        "app/services/action_layer/global_tools/company_policy.py": "# Tool nội bộ: Tra cứu chính sách",

        "app/services/action_layer/personal_tools/__init__.py": "",
        "app/services/action_layer/personal_tools/google_calendar.py": "# Tool cá nhân: Lịch",
        "app/services/action_layer/personal_tools/gmail_client.py": "# Tool cá nhân: Email",
        "app/services/action_layer/personal_tools/auth_checker.py": "# Kiểm tra token của tool cá nhân",

        # --- Local Layer (RAG) ---
        "app/services/local_layer/__init__.py": "",
        "app/services/local_layer/rag_engine.py": "# Logic RAG chính",
        "app/services/local_layer/vector_store.py": "# Kết nối ChromaDB",
        "app/services/local_layer/embeddings.py": "# Load model embedding local",
        "app/services/local_layer/web_search.py": "# Tavily Search Client",

        # --- Response Layer ---
        "app/services/synthesizer/__init__.py": "",
        "app/services/synthesizer/ollama_client.py": "# Tổng hợp câu trả lời cuối cùng",

        # Database
        "app/database/__init__.py": "",
        "app/database/session.py": "# Kết nối DB",
        "app/database/models.py": "# Định nghĩa Table User, Token...",

        # --- Data & Tests ---
        "data/vector_db/.gitkeep": "",  # Giữ thư mục trống
        "data/documents/.gitkeep": "",
        "tests/__init__.py": "",
        "tests/test_rag.py": "",
        "tests/test_tools.py": ""
    }

    print(f"🚀 Bắt đầu tạo dự án tại: {os.path.abspath(project_root)}")

    for path, content in structure.items():
        # Tạo đường dẫn đầy đủ
        full_path = os.path.join(project_root, path)
        directory = os.path.dirname(full_path)

        # Tạo thư mục nếu chưa tồn tại
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"   📁 Tạo thư mục: {directory}")

        # Tạo file và ghi nội dung
        if not os.path.exists(full_path):
            with open(full_path, "w", encoding="utf-8") as f:
                if content:
                    f.write(content)
            print(f"   📄 Tạo file: {path}")
        else:
            print(f"   ⚠️  File đã tồn tại (bỏ qua): {path}")

    print("\n✅ HOÀN TẤT! Cấu trúc dự án đã sẵn sàng.")
    print(f"👉 Bước tiếp theo: \n   cd {project_root}\n   pip install -r requirements.txt")


if __name__ == "__main__":
    create_project_structure()