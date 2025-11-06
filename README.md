# Rede Social do Futebol Feminino

## Integrantes do Grupo

- **Eduardo Duran** - RM: 562017
- **Henrique Castro** - RM: 564560
- **Fernando Bellegarde** - RM: 564169
- **Giovana Parreira** - RM: 562275
- **Julia Pompeu** - RM: 561955

## Descrição do Projeto

Este projeto é uma aplicação de terminal desenvolvida em Python que simula uma rede social voltada para o público do futebol feminino. Usuárias podem criar contas, postar vídeos, curtir, comentar, visualizar estatísticas e interagir em um ambiente seguro e dedicado ao esporte. O sistema possui funcionalidades administrativas para gerenciamento de usuários, vídeos e análise de atividades.

## Funcionalidades Principais

- **Cadastro e Login de Usuário**: Permite criar contas de jogadora ou torcedora, com validação de email e senha.
- **Postagem de Vídeos**: Usuárias podem postar vídeos com título, descrição e link.
- **Feed de Vídeos**: Visualização de vídeos postados, com navegação, curtidas e comentários.
- **Gerenciamento de Vídeos**: Edição, exclusão e gerenciamento de comentários dos próprios vídeos.
- **Perfil de Usuário**: Visualização e edição de perfil, incluindo nome, biografia e senha.
- **Administração**: Usuário administrador pode visualizar estatísticas, gerenciar todos os usuários e vídeos, e acessar relatórios de atividades.
- **Persistência**: Todos os dados são salvos em arquivos JSON (`usuarios.json`, `videos.json`, `curtidas.json`).

## Como Executar

1. **Pré-requisitos**: Ter Python 3 instalado no computador.
2. **Arquivos necessários**: Certifique-se de que os arquivos `app.py`, `usuarios.json`, `videos.json` e `curtidas.json` estejam na mesma pasta.
3. **Execução**:

```powershell
python app.py
```

4. **Login de Administrador (para testes rápidos)**:
   - **Email**: admin@futebolfeminino.com
   - **Senha**: admin123

## Estrutura dos Arquivos

- `app.py`: Código principal da aplicação.
- `usuarios.json`: Dados dos usuários cadastrados.
- `videos.json`: Dados dos vídeos postados.
- `curtidas.json`: Registro de curtidas e comentários (feed de atividades).

## Fluxo Básico de Uso

1. **Tela Inicial**: Escolha entre entrar, criar conta ou sair.
2. **Menu Principal**: Acesso ao perfil, feed de vídeos, postagem, gerenciamento e opções administrativas (se admin).
3. **Administração**: Estatísticas do sistema, gerenciamento de usuários e vídeos, relatórios de atividades.

## Funcionalidades Administrativas

- Visualizar estatísticas gerais (usuários, vídeos, curtidas, comentários).
- Listar, detalhar e excluir usuários.
- Listar, detalhar e excluir vídeos.
- Gerenciar comentários de qualquer vídeo.
- Relatório de atividades recentes (curtidas e comentários).

## Observações Técnicas

- O sistema utiliza persistência em arquivos JSON, facilitando testes e portabilidade.
- O código está estruturado em uma única classe principal (`RedeSocialFutebolFeminino`).
- Há exemplos de usuários e vídeos criados automaticamente na primeira execução.
- O login de admin está disponível para facilitar a correção e testes.
