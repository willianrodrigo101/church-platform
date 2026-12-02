"""
Registro central de todos os models do SQLAlchemy.
Importar este arquivo no main.py garante que todos os models
sao registrados no Base.metadata antes de qualquer consulta.
"""
from app.core.database.base import Base

# Importar todos os models existentes no projeto
from app.modules.anexos.models import Anexo
from app.modules.apresentacoes.models import Apresentacao
from app.modules.cuidado.models import Acompanhamento
from app.modules.documentos.models import Documento

from app.modules.estudo.models import (
    TrilhaFormacao, Curso, ModuloCurso, ConteudoModulo, Turma,
    Matricula, ProgressoModulo, Presenca, Quiz, PerguntaQuiz,
    TentativaQuiz, Comentario, Badge, Conquista, Certificado,
    Anotacao, FerramentaEstudo,
)

from app.modules.eventos.models import Evento, Inscricao
from app.modules.igreja.models import Igreja
from app.modules.jornada.models import Trilha, EtapaTrilha, Progresso, ProgressoEtapa
from app.modules.oracao.models import PedidoOracao
from app.modules.pessoas.models import Pessoa
from app.modules.usuarios.models import Usuario, TokenResetSenha

__all__ = [
    "Base",
    # anexos
    "Anexo",
    # apresentacoes
    "Apresentacao",
    # cuidado
    "Acompanhamento",
    # documentos
    "Documento",
    # estudo
    "TrilhaFormacao", "Curso", "ModuloCurso", "ConteudoModulo", "Turma",
    "Matricula", "ProgressoModulo", "Presenca", "Quiz", "PerguntaQuiz",
    "TentativaQuiz", "Comentario", "Badge", "Conquista", "Certificado",
    "Anotacao", "FerramentaEstudo",
    # eventos
    "Evento", "Inscricao",
    # igreja
    "Igreja",
    # jornada
    "Trilha", "EtapaTrilha", "Progresso", "ProgressoEtapa",
    # oracao
    "PedidoOracao",
    # pessoas
    "Pessoa",
    # usuarios
    "Usuario", "TokenResetSenha",
]
