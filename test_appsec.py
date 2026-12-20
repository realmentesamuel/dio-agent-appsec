import ast
from pathlib import Path
import unittest
from app import banco_demo, login

ROOT = Path(__file__).resolve().parent


class TestLogin(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.conn = banco_demo()

    @classmethod
    def tearDownClass(cls):
        cls.conn.close()

    def test_login_valido(self):
        self.assertTrue(login(self.conn, "aluno", "senha-ficticia-de-teste"))

    def test_senha_incorreta(self):
        self.assertFalse(login(self.conn, "aluno", "incorreta"))

    def test_usuario_inexistente(self):
        self.assertFalse(login(self.conn, "desconhecido", "incorreta"))

    def test_apostrofo_literal(self):
        self.assertTrue(login(self.conn, "d'agua", "outra-ficticia"))

    def test_apostrofo_em_nome_inexistente(self):
        self.assertFalse(login(self.conn, "nome'novato", "incorreta"))

    def test_consulta_parametrizada(self):
        arvore = ast.parse((ROOT / "app.py").read_text())
        chamadas = [n for n in ast.walk(arvore) if isinstance(n, ast.Call)
                    and isinstance(n.func, ast.Attribute) and n.func.attr == "execute"]
        self.assertTrue(chamadas)
        for chamada in chamadas:
            self.assertIsInstance(chamada.args[0], ast.Constant)
            if "?" in chamada.args[0].value:
                self.assertEqual(len(chamada.args), 2)


class TestIntegracaoSkill(unittest.TestCase):
    def test_registro(self):
        agents = (ROOT / "AGENTS.md").read_text()
        self.assertIn("| Análise de vulnerabilidades |", agents)
        self.assertIn("skills/vulnerability-analysis/SKILL.md", agents)
        self.assertIn("agent/knowledge/security-basics.md", agents)

    def test_frontmatter_e_etapas(self):
        skill = (ROOT / "skills/vulnerability-analysis/SKILL.md").read_text()
        self.assertTrue(skill.startswith("---\nname: vulnerability-analysis\ndescription:"))
        for secao in ("contexto", "Classifique", "correção", "Padronize"):
            self.assertIn(secao, skill)

    def test_arquivos_referenciados(self):
        for nome in ("agent/persona.md", "agent/knowledge/security-basics.md",
                     "skills/vulnerability-analysis/README.md", "casos-de-teste.md"):
            self.assertTrue((ROOT / nome).read_text().strip())


if __name__ == "__main__":
    unittest.main()
