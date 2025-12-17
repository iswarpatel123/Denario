# Developer Guide and Architecture Overview

## Architecture Overview

Denario is a research workflow automation tool that orchestrates multiple LLM agents to generate ideas, methods, experiments, and research papers.

The core logic resides in `denario/`:

- **`denario.py`**: The main façade class `Denario` that coordinates the entire workflow.
- **`key_manager.py`**: Manages API keys and configuration from environment variables.
- **`llm.py`**: Defines available LLM models and their properties.
- **`utils.py`**: Utility functions for file handling and LLM parsing.
- **`idea.py`**: Handles idea generation using `cmbagent`.
- **`method.py`**: Handles methodology generation using `cmbagent`.
- **`experiment.py`**: Handles experiment execution and analysis using `cmbagent`.

### Agent Backends

Denario uses two main backends for agents:

1.  **`cmbagent`**: Used for complex planning and control tasks (Idea, Method, Experiment/Analysis).
2.  **`LangGraph`**: Used for faster/simpler workflows (Fast Idea, Fast Methods, Literature Search, Paper Writing, Referee).

### Module-Specific LLM Configuration

Denario supports configuring distinct LLM endpoints (OpenAI-compatible) for each module. This allows using different models or providers for different steps of the research process.

The configuration is handled via environment variables. For each module, you can specify:
- `API_KEY`: The API key for authentication.
- `BASE_URL`: The base URL of the OpenAI-compatible endpoint.
- `MODEL`: The model name to request.

#### Modules and Environment Variables

1.  **Generate Ideas** (`Idea` class)
    -   `IDEA_API_KEY`
    -   `IDEA_BASE_URL`
    -   `IDEA_MODEL`

2.  **Methods** (`Method` class)
    -   `METHODS_API_KEY`
    -   `METHODS_BASE_URL`
    -   `METHODS_MODEL`

3.  **Analysis** (`Experiment` class)
    -   `ANALYSIS_API_KEY`
    -   `ANALYSIS_BASE_URL`
    -   `ANALYSIS_MODEL`

4.  **Paper Writing** (`get_paper` / `paper_agents`)
    -   `PAPER_WRITING_API_KEY`
    -   `PAPER_WRITING_BASE_URL`
    -   `PAPER_WRITING_MODEL`

5.  **Paper Review** (`referee`)
    -   `PAPER_REVIEW_API_KEY`
    -   `PAPER_REVIEW_BASE_URL`
    -   `PAPER_REVIEW_MODEL`

6.  **Citation Search** (`get_keywords`, `literature` task)
    -   `CITATION_API_KEY`
    -   `CITATION_BASE_URL`
    -   `CITATION_MODEL`
    -   Note: This module defaults to Perplexity API if not overridden.

7.  **Check Idea** (`check_idea`, `literature` task)
    -   `CHECK_IDEA_API_KEY`
    -   `CHECK_IDEA_BASE_URL`
    -   `CHECK_IDEA_MODEL`

### Implementation Details

-   **`KeyManager`**: Extended to load these module-specific variables.
-   **Monkeypatching**: To support custom `base_url` in `cmbagent`, a monkeypatch is applied to `cmbagent.utils.get_model_config` in `denario/__init__.py`. This allows passing `base_url` via the `api_keys` dictionary.
-   **LangGraph Agents**: The `preprocess_node` in `reader.py` (both in `langgraph_agents` and `paper_agents`) initializes the LLM client using the module-specific configuration if present.

## Code Flow

1.  **Initialization**: `Denario` initializes `KeyManager` which loads env vars.
2.  **Execution**: When a method like `get_idea()` is called:
    -   It retrieves the specific keys/urls from `KeyManager`.
    -   It constructs a custom `api_keys` dictionary (including `base_url`).
    -   It passes this to `cmbagent` or `LangGraph` builders.
3.  **LLM Call**:
    -   For `cmbagent`: The monkeypatched `get_model_config` injects `base_url` into the LLM config. `autogen` (underlying cmbagent) then uses this to call the endpoint.
    -   For `LangGraph`: The `reader.py` explicitly instantiates `ChatOpenAI` (or others) with `openai_api_base` set to the custom URL.
