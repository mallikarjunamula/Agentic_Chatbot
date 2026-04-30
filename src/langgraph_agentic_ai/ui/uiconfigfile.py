from configparser import ConfigParser


class Config:
    def __init__(self, config_file="./src/langgraph_agentic_ai/ui/uiconfigfile.ini"):
        self.config = ConfigParser()
        self.config.read(config_file)

    def _get_list(self, key, default=""):
        value = self.config["DEFAULT"].get(key, default)
        if not value:
            return []
        return [item.strip() for item in value.split(",")]

    def _get_string(self, key, default=""):
        return self.config["DEFAULT"].get(key, default)

    def get_llm_options(self):
        return self._get_list("LLM_OPTIONS", "gpt-4o")

    def get_usecase_options(self):
        return self._get_list("USECASE_OPTIONS", "general")

    def get_groq_model_options(self):
        return self._get_list("GROQ_MODEL_OPTIONS", "mixtral")

    def get_page_title(self):
        return self._get_string("PAGE_TITLE", "Agentic AI")