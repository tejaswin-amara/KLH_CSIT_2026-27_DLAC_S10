import ast
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_notebook(relative_path):
    return json.loads((ROOT / relative_path).read_text(encoding="utf-8"))


def source_text(notebook):
    return "\n".join(
        "".join(cell.get("source", []))
        for cell in notebook["cells"]
    )


class NotebookSafetyTests(unittest.TestCase):
    def test_skill04_never_deletes_workspace_or_changes_global_git_identity(self):
        source = source_text(read_notebook("Skills/skill 04/VISIONPORT.ipynb"))
        self.assertNotIn("shutil.rmtree", source)
        self.assertNotIn('"--global"', source)
        self.assertIn("tempfile.mkdtemp", source)

    def test_skill05_uses_guarded_extractor_not_extractall(self):
        notebook = read_notebook("Skills/skill 05/TRAFFIC IMAGE PROCESSING.ipynb")
        executable_source = "\n".join(
            "".join(cell.get("source", []))
            for cell in notebook["cells"]
            if cell["cell_type"] == "code"
        )
        self.assertIn("safe_extract_zip", executable_source)
        self.assertNotIn("extractall(", executable_source)

    def test_skill13_has_no_mock_engine_or_fake_timing_fallback(self):
        source = source_text(read_notebook("Skills/skill 13/DLAC_Skill_13.ipynb"))
        self.assertNotIn("TRT_MOCK_ENGINE_DATA", source)
        self.assertNotIn("Simulating benchmark", source)
        self.assertNotIn("18.5 if not is_b4", source)
        self.assertIn('"SKIPPED"', source)
        self.assertIn("execute_async_v3", source)

    def test_changed_notebook_python_cells_are_syntactically_valid(self):
        changed = [
            "Skills/skill 01/visionport_object_detection.ipynb",
            "Skills/skill 04/VISIONPORT.ipynb",
            "Skills/skill 05/TRAFFIC IMAGE PROCESSING.ipynb",
            "Skills/skill 07/Deep_Learning_Experiment_7.ipynb",
            "Skills/skill 08/8_GPU_Inference_Execution_Path_and_System_Level_Bottleneck_Identification.ipynb",
            "Skills/skill 10/10_Prepare_YOLO_Style_Detector_for_Export_Inference_Wrapper_and_Tensor.ipynb",
            "Skills/skill 11/PyTorch_to_ONNX_Export_Pipeline_and_ONNX_Graph_Validation.ipynb",
            "Skills/skill 12/DLAC Skill 12.ipynb",
            "Skills/skill 13/DLAC_Skill_13.ipynb",
        ]
        for path in changed:
            notebook = read_notebook(path)
            for index, cell in enumerate(notebook["cells"]):
                if cell["cell_type"] != "code":
                    continue
                source = "".join(cell.get("source", []))
                python_lines = [
                    line for line in source.splitlines()
                    if not line.lstrip().startswith(("%", "!"))
                ]
                with self.subTest(path=path, cell=index):
                    ast.parse("\\n".join(python_lines), filename=f"{path}:cell-{index}")

    def test_changed_notebooks_do_not_keep_stale_execution_outputs(self):
        changed = [
            "Skills/skill 01/visionport_object_detection.ipynb",
            "Skills/skill 04/VISIONPORT.ipynb",
            "Skills/skill 05/TRAFFIC IMAGE PROCESSING.ipynb",
            "Skills/skill 07/Deep_Learning_Experiment_7.ipynb",
            "Skills/skill 08/8_GPU_Inference_Execution_Path_and_System_Level_Bottleneck_Identification.ipynb",
            "Skills/skill 10/10_Prepare_YOLO_Style_Detector_for_Export_Inference_Wrapper_and_Tensor.ipynb",
            "Skills/skill 11/PyTorch_to_ONNX_Export_Pipeline_and_ONNX_Graph_Validation.ipynb",
            "Skills/skill 12/DLAC Skill 12.ipynb",
            "Skills/skill 13/DLAC_Skill_13.ipynb",
        ]
        for path in changed:
            with self.subTest(path=path):
                notebook = read_notebook(path)
                for cell in notebook["cells"]:
                    if cell["cell_type"] == "code":
                        self.assertEqual(cell.get("outputs", []), [])
                        self.assertIsNone(cell.get("execution_count"))


if __name__ == "__main__":
    unittest.main()
