import json
import unittest
from pathlib import Path


class TestKrknctlInputMetadata(unittest.TestCase):
    def test_kubevirt_cluster_suggestions_use_structured_metadata(self):
        path = Path(__file__).resolve().parents[1] / "containers/krknctl-input.json"
        fields = {field.get("variable"): field for field in json.loads(path.read_text())}

        expected = {
            "KUBE_VIRT_NAMESPACE": {"source": "namespace_name"},
            "KUBE_VIRT_NAME": {
                "source": "vmi_name",
                "namespace_variable": "KUBE_VIRT_NAMESPACE",
            },
            "KUBE_VIRT_SSH_NODE": {"source": "node_name"},
            "KUBE_VIRT_NODE_NAME": {"source": "node_name"},
        }
        for variable, metadata in expected.items():
            with self.subTest(variable=variable):
                self.assertEqual(fields[variable]["cluster_object"], metadata)
                self.assertFalse(
                    any(key.startswith("cluster_object_") for key in fields[variable])
                )
