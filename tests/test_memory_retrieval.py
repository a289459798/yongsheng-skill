from tools.runtime.memory_retriever import list_memory_files


def test_list_memory_files_finds_sample_memory() -> None:
    files = list_memory_files("personas/sample-echo")
    assert any(file.endswith("hangzhou.md") for file in files)
