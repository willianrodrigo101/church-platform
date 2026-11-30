# ESTADO ATUAL — CHURCH PLATFORM
> Última atualização: 30/11/2026

## 🎯 O QUE É O PROJETO
Church Platform — Plataforma SaaS pastoral multi-igreja.
Pergunta central: "Quem precisa de atenção hoje?"
Visão: Pastor abre o sistema e em 30 segundos sabe quem precisa de cuidado.
Missão: Nenhuma pessoa da igreja deve cair no esquecimento.

## 🌍 ESTADO ATUAL — NO AR
- URL produção: https://church-platform-production.up.railway.app
- Login: pastor@igreja.com / senha123
- Código: github.com/willianrodrigo101/church-platform
- Railway: railway.com/project/elegant-flow
- Status: ACTIVE

## 📊 MÓDULOS IMPLEMENTADOS (11)
1. Autenticação — OK
2. Dashboard — OK
3. Notificações — OK
4. Igrejas — OK
5. Pessoas + Aniversariantes — OK
6. Cuidado Pastoral — OK
7. Oração — OK
8. Eventos — OK
9. Jornada — OK
10. Anexos — OK
11. Estudo (Blocos 1, 2, 3) — OK

## 🔒 PERMISSÕES POR ROLE — NO AR
- permissions.py (22 funções, 249 linhas) — OK
- Filtro de leitura em /pessoas — OK
- Filtro de leitura em /acompanhamentos — OK
- Filtro de leitura em /oracoes — OK
- Bloqueio de escrita em /pessoas — OK
- Bloqueio de escrita em /eventos — OK
- Bloqueio de escrita em /acompanhamentos — OK
- Bloqueio de escrita em /jornada — OK
- Bloqueio de escrita em /estudo (38 chamadas _exigir) — OK

## ⏳ O QUE FALTA NA ETAPA 1
Bloco 5 — Frontend esconde abas/botões por role (30-45 min)
- Mexe em frontend/web/index.html (~381 KB)
- Copiar para backend/app/static/index.html
- Testar como admin, pastor, líder, membro

Regra de visibilidade:
- inicio: todos
- igrejas: só admin
- pessoas: todos (membro só vê ele mesmo)
- cuidado: admin, pastor, lider
- oracao: todos (membro só vê públicas)
- eventos: todos
- jornada: todos
- estudo: todos
- usuarios: só admin

## 📋 FILA DE PRÓXIMOS PASSOS
A) Bloco 5 — Frontend esconde abas/botões (30-45 min) — PRÓXIMO
B) Etapa 2 — Sigilo pastoral reforçado (20 min)
C) Timeline da pessoa (1-2h)
D) Próximo passo automático (2h)
E) Bloco 4 do Estudo — certificados + IA (2h)
F) Módulo Financeiro (4h)
G) Domínio próprio (1h)

## 💻 AMBIENTE TÉCNICO
- Máquina: PC (C:\Users\PC\Documents\CHURCH_PLATFORM)
- Venv: .venv na pasta backend
- Python: 3.12.7 (NÃO usar 3.14)
- Backend: FastAPI + SQLAlchemy async
- Banco local: PostgreSQL 16 no Docker (porta 5433)
- Frontend: HTML/CSS/JS único em frontend/web/index.html (~381 KB)
- Auth: JWT
- Docker: backend + db

Como subir:
cd C:\Users\PC\Documents\CHURCH_PLATFORM
docker compose up -d
Frontend: http://localhost:8000/
Swagger: http://127.0.0.1:8000/docs
Login: pastor@igreja.com / senha123

## 🚧 PROBLEMAS JÁ RESOLVIDOS (não repetir)
1. Python 3.14 não funciona — usar 3.12
2. Venv não ativada — & ".\.venv\Scripts\Activate.ps1"
3. BOM UTF-8 — ler como bytes e remover \xef\xbb\xbf
4. CRLF vs LF — normalizar \r\n para \n
5. Scripts que editam código — linha-por-linha, não regex
6. Docker não recarrega — docker compose up -d --build backend
7. VS Code trunca cola grande — colar em pedaços de ~5 KB
8. Emoji em Python quebra — ZERO emoji no backend
9. Sync frontend/backend — Copy-Item .\frontend\web\index.html .\backend\app\static\index.html -Force
10. ForbiddenError não existe — usar PermissionDeniedError

## 📋 MÉTODO DE TRABALHO
Regra de ouro: A IA faz o trabalho técnico. O usuário executa o que a IA manda.
- Comando PowerShell pronto pra copiar e colar
- Código COMPLETO (arquivo inteiro, nunca "troca a linha X")
- Blocos pequenos — um passo por vez
- "Esperado:" em cada passo
- "📋 Me manda:" no final

## 🎯 CONTEXTO HUMANO
- Nome: Willian (Pastor Willian)
- Nível técnico: Iniciante em programação
- Igreja: CASA DE ORACAO PARA TODOS OS POVOS
- Visão: Plataforma que sirva igrejas brasileiras de verdade

## 🚀 COMO INICIAR A NOVA CONVERSA
Cole este documento inteiro e diga:
"Esse é o ESTADO_ATUAL.md do projeto Church Platform. Vamos continuar de onde paramos. O próximo passo é o Bloco 5 — frontend esconde abas/botões por role. Siga o método de trabalho descrito."

## ✅ RESUMO EM UMA FRASE
Church Platform é um SaaS pastoral multi-igreja com 11 módulos funcionando, no ar no Railway, com backend de permissões por role blindado. Falta só o Bloco 5 (frontend esconde abas/botões) pra fechar a Etapa 1.