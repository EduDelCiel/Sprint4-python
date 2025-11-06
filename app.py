import re
import time
import json
import os
import uuid


"""Professor para nao ter ficar lendo o codigo inteiro
da vou passar o login do admin para que o senhor nao tenha que cacar no codigo
ai o senhor pode testar as funcoes de admin e de usuario

email: admin@futebolfeminino.com
senha: admin123
 """
class RedeSocialFutebolFeminino:
    """
    classe principal da Rede Social de Futebol Feminino
    gerencia os usuários, vídeos, curtidas e comentários com persistência em JSON
    """
    
    def __init__(self):
        # Inicializa variáveis e carrega dados
        self.usuario_logado = None
        self.videos = []
        self.curtidas = []  
        self.arquivo_usuarios = 'usuarios.json'
        self.arquivo_videos = 'videos.json'
        self.arquivo_curtidas = 'curtidas.json'  
        
        # Carrega dados existentes
        self.usuarios = self.carregar_usuarios()
        self.videos = self.carregar_videos()
        self.curtidas = self.carregar_curtidas()

        #  Adiciona dados de exemplo e admin padrão
        self.adicionar_usuarios_exemplo()
        self.adicionar_videos_exemplo()
        self.adicionar_admin_padrao()

    # Responsável por carregar e salvar dados em arquivos JSON
    
    def carregar_usuarios(self):
        """
        carrega usuários do arquivo JSON
        retorna lista vazia se arquivo não existir ou houver erro
        """
        try:
            if os.path.exists(self.arquivo_usuarios):
                with open(self.arquivo_usuarios, 'r', encoding='utf-8') as arquivo:
                    return json.load(arquivo)
            return []
        except (json.JSONDecodeError, IOError) as e:
            print(f"❌ Erro ao carregar usuários: {e}")
            return []
    
    def carregar_videos(self):
        """
        carrega vídeos do arquivo JSON
        retorna lista vazia se arquivo não existir ou houver erro
        """
        try:
            if os.path.exists(self.arquivo_videos):
                with open(self.arquivo_videos, 'r', encoding='utf-8') as arquivo:
                    return json.load(arquivo)
            return []
        except (json.JSONDecodeError, IOError) as e:
            print(f"❌ Erro ao carregar vídeos: {e}")
            return []
    
    def carregar_curtidas(self):
        """
        carrega curtidas do arquivo JSON
        retorna lista vazia se arquivo não existir ou houver erro
        """
        try:
            if os.path.exists(self.arquivo_curtidas):
                with open(self.arquivo_curtidas, 'r', encoding='utf-8') as arquivo:
                    return json.load(arquivo)
            return []
        except (json.JSONDecodeError, IOError) as e:
            print(f"❌ Erro ao carregar curtidas: {e}")
            return []
    
    def salvar_usuarios(self):
        # Salva lista de usuários no arquivo JSON
        try:
            with open(self.arquivo_usuarios, 'w', encoding='utf-8') as arquivo:
                json.dump(self.usuarios, arquivo, ensure_ascii=False, indent=2)
            return True
        except IOError as e:
            print(f"❌ Erro ao salvar usuários: {e}")
            return False
    
    def salvar_videos(self):
        # Salva lista de vídeos no arquivo JSON
        try:
            with open(self.arquivo_videos, 'w', encoding='utf-8') as arquivo:
                json.dump(self.videos, arquivo, ensure_ascii=False, indent=2)
            return True
        except IOError as e:
            print(f"❌ Erro ao salvar vídeos: {e}")
            return False
    
    def salvar_curtidas(self):
        # Salva lista de curtidas no arquivo JSON
        try:
            with open(self.arquivo_curtidas, 'w', encoding='utf-8') as arquivo:
                json.dump(self.curtidas, arquivo, ensure_ascii=False, indent=2)
            return True
        except IOError as e:
            print(f"❌ Erro ao salvar curtidas: {e}")
            return False

    # Funções auxiliares
    
    def adicionar_admin_padrao(self):
        # Adiciona conta administrativa padrão se não existir
        try:
            admin_existe = any(u.get('tipo') == 'admin' for u in self.usuarios)
            if not admin_existe:
                admin_padrao = {
                    'id': str(uuid.uuid4()),
                    'email': 'admin@futebolfeminino.com',
                    'senha': 'admin123',
                    'username': 'admin_sistema',
                    'nome_real': 'Administrador do Sistema',
                    'tipo': 'admin',
                    'biografia': 'Administrador da Rede Social de Futebol Feminino 🔧'
                }
                self.usuarios.append(admin_padrao)
                self.salvar_usuarios()
                print("👑 Conta administrativa padrão criada!")
                print("📧 Email: admin@futebolfeminino.com")
                print("🔒 Senha: admin123")
        except Exception as e:
            print(f"❌ Erro ao criar admin padrão: {e}")
    
    def is_admin(self):
        # Verifica se o usuário logado é administrador
        return self.usuario_logado and self.usuario_logado.get('tipo') == 'admin'

    # CRUD - Usuários e Vídeos
    
    def criar_usuario(self, usuario_data):
        """
        CREATE: Cria novo usuário
        Args:
            usuario_data: Dicionário com dados do usuário
        Returns:
            bool: True se criado com sucesso, False caso contrário
        """
        try:
            # Validação de email único
            if any(u['email'] == usuario_data['email'] for u in self.usuarios):
                print("❌ Este email já está cadastrado!")
                return False
            
            # Validação de username único
            if any(u['username'] == usuario_data['username'] for u in self.usuarios):
                print("❌ Este nome de usuário já existe!")
                return False
            
            self.usuarios.append(usuario_data)
            return self.salvar_usuarios()
            
        except Exception as e:
            print(f"❌ Erro ao criar usuário: {e}")
            return False
    
    def buscar_usuario_por_email(self, email):
        """
        READ: Busca usuário por email
        Args:
            email: Email do usuário a buscar
        Returns:
            dict: Dados do usuário ou None se não encontrado
        """
        try:
            for usuario in self.usuarios:
                if usuario['email'] == email:
                    return usuario
            return None
        except Exception as e:
            print(f"❌ Erro ao buscar usuário: {e}")
            return None
    
    def atualizar_usuario(self, email, novos_dados):
        """
        UPDATE: Atualiza dados do usuário
        Args:
            email: Email do usuário a atualizar
            novos_dados: Dicionário com dados atualizados
        Returns:
            bool: True se atualizado com sucesso
        """
        try:
            for i, usuario in enumerate(self.usuarios):
                if usuario['email'] == email:
                    # mantém o ID original
                    novos_dados['id'] = usuario['id']
                    self.usuarios[i] = novos_dados
                    
                    # atualiza usuário logado se for o mesmo
                    if self.usuario_logado and self.usuario_logado['email'] == email:
                        self.usuario_logado = novos_dados
                    
                    return self.salvar_usuarios()
            return False
        except Exception as e:
            print(f"❌ Erro ao atualizar usuário: {e}")
            return False
    
    def excluir_usuario(self, email):
        """
        DELETE: Exclui usuário do sistema
        Args:
            email: Email do usuário a excluir
        Returns:
            bool: True se excluído com sucesso
        """
        try:
            for i, usuario in enumerate(self.usuarios):
                if usuario['email'] == email:
                    # remove vídeos do usuário
                    self.videos = [v for v in self.videos if v['autor'] != usuario['username']]
                    
                    # remove usuário
                    self.usuarios.pop(i)
                    
                    # remove curtidas do usuário
                    self.curtidas = [c for c in self.curtidas if c.get('usuario_id') != usuario['id']]
                    
                    # salva todas as alterações
                    self.salvar_usuarios()
                    self.salvar_videos()
                    self.salvar_curtidas()
                    
                    # desloga se for o usuário atual
                    if self.usuario_logado and self.usuario_logado['email'] == email:
                        self.usuario_logado = None
                    
                    return True
            return False
        except Exception as e:
            print(f"❌ Erro ao excluir usuário: {e}")
            return False

    # Videos CRUD
    
    def criar_video(self, video_data):
        """
        CREATE: Cria novo vídeo
        Args:
            video_data: Dicionário com dados do vídeo
        Returns:
            bool: True se criado com sucesso
        """
        try:
            self.videos.append(video_data)
            return self.salvar_videos()
        except Exception as e:
            print(f"❌ Erro ao criar vídeo: {e}")
            return False
    
    def buscar_videos_por_autor(self, username):
        """
        READ: Busca vídeos por autor
        Args:
            username: Nome de usuário do autor
        Returns:
            list: Lista de vídeos do autor
        """
        try:
            return [v for v in self.videos if v['autor'] == username]
        except Exception as e:
            print(f"❌ Erro ao buscar vídeos: {e}")
            return []
    
    def atualizar_video(self, video_id, novos_dados):
        """
        UPDATE: Atualiza dados do vídeo
        Args:
            video_id: ID do vídeo a atualizar
            novos_dados: Dicionário com dados atualizados
        Returns:
            bool: True se atualizado com sucesso
        """
        try:
            for i, video in enumerate(self.videos):
                if video['id'] == video_id:
                    # Mantém dados imutáveis
                    novos_dados['id'] = video_id
                    novos_dados['autor'] = video['autor']
                    self.videos[i] = novos_dados
                    return self.salvar_videos()
            return False
        except Exception as e:
            print(f"❌ Erro ao atualizar vídeo: {e}")
            return False
    
    def excluir_video(self, video_id):
        """
        DELETE: Exclui vídeo do sistema
        Args:
            video_id: ID do vídeo a excluir
        Returns:
            bool: True se excluído com sucesso
        """
        try:
            for i, video in enumerate(self.videos):
                if video['id'] == video_id:
                    self.videos.pop(i)
                    
                    # Remove curtidas do vídeo
                    self.curtidas = [c for c in self.curtidas if c.get('video_id') != video_id]
                    
                    self.salvar_videos()
                    self.salvar_curtidas()
                    return True
            return False
        except Exception as e:
            print(f"❌ Erro ao excluir vídeo: {e}")
            return False

    # ========== VALIDAÇÕES E TRATAMENTO DE ERROS ==========
    
    def validar_email(self, email):
        """
        Valida formato do email
        Args:
            email: Email a validar
        Returns:
            bool: True se válido
        """
        try:
            # Formato diferente para admin
            if self.usuario_logado and self.is_admin():
                formato_valido = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            else:
                formato_valido = r'^[a-zA-Z0-9._%+-]+@gmail\.com$'
            
            return re.match(formato_valido, email) is not None
        except Exception as e:
            print(f"❌ Erro na validação do email: {e}")
            return False
    
    def validar_senha(self, senha):
        """
        Valida força da senha
        Args:
            senha: Senha a validar
        Returns:
            tuple: (bool, str) - (válida, mensagem)
        """
        try:
            if len(senha) < 6:
                return False, "Senha muito curta! Mínimo 6 caracteres."
            return True, "Senha válida."
        except Exception as e:
            return False, f"Erro na validação: {e}"
    
    def validar_dados_video(self, titulo, descricao, link):
        """
        Valida dados do vídeo
        Args:
            titulo, descricao, link: Dados a validar
        Returns:
            tuple: (bool, str) - (válido, mensagem)
        """
        try:
            if not titulo.strip():
                return False, "Título é obrigatório!"
            if not descricao.strip():
                return False, "Descrição é obrigatória!"
            if not link.strip():
                return False, "Link é obrigatório!"
            return True, "Dados válidos."
        except Exception as e:
            return False, f"Erro na validação: {e}"

    # dados de exemplo
    
    def adicionar_usuarios_exemplo(self):
        # Adiciona usuários de exemplo se não existirem
        try:
            usuarios_exemplo = [
                {
                    'id': str(uuid.uuid4()),
                    'email': 'jogadora10@gmail.com',
                    'senha': 'senha123',
                    'username': 'jogadora10',
                    'nome_real': 'Maria Silva',
                    'tipo': 'jogadora',
                    'biografia': 'Jogadora profissional de futebol ⚽'
                },
                {
                    'id': str(uuid.uuid4()),
                    'email': 'carol_goleira@gmail.com',
                    'senha': 'senha123',
                    'username': 'carol_goleira',
                    'nome_real': 'Carolina Santos',
                    'tipo': 'jogadora',
                    'biografia': 'Goleira apaixonada pelo esporte 🧤'
                },
                {
                    'id': str(uuid.uuid4()),
                    'email': 'bia_torcedora@gmail.com',
                    'senha': 'senha123',
                    'username': 'bia_torcedora',
                    'nome_real': 'Beatriz Oliveira',
                    'tipo': 'torcedora',
                    'biografia': 'Torcedora fanática do futebol feminino! 💜'
                }
            ]
            
            for usuario_exemplo in usuarios_exemplo:
                if not any(u['email'] == usuario_exemplo['email'] for u in self.usuarios):
                    self.criar_usuario(usuario_exemplo)
                    
        except Exception as e:
            print(f"❌ Erro ao adicionar usuários exemplo: {e}")
    
    def adicionar_videos_exemplo(self):
        # Adiciona vídeos de exemplo se não existirem
        try:
            if not self.videos:
                videos_exemplo = [
                    {
                        'id': str(uuid.uuid4()),
                        'titulo': 'Gol incrível no último minuto! ⚽️',
                        'descricao': 'Gol de falta decisivo no clássico contra o maior rival. Que emoção!',
                        'autor': 'jogadora10',
                        'link': "https://example.com/video1",
                        'visualizacoes': 12500,
                        'likes': 980,
                        'curtidas': [],
                        'comentarios': [
                            {"usuario_id": '', "comentario": "Que golaço! Parabéns! 🎉"},
                            {"usuario_id": '', "comentario": "Incrível! Você merece todo esse sucesso! 👏"},
                        ]
                    },
                    {
                        'id': str(uuid.uuid4()),
                        'titulo': 'Melhores defesas da temporada 🧤',
                        'descricao': 'Compilação das defesas que garantiram nossa classificação!',
                        'autor': 'carol_goleira',
                        'link': "https://example.com/video2",
                        'visualizacoes': 8900,
                        'likes': 750,
                        'curtidas': [],
                        'comentarios': [
                            {"usuario_id": '', "comentario": "Você é uma parede! Incrível! 🙌"},
                        ]
                    }
                ]
                
                for video in videos_exemplo:
                    self.criar_video(video)
                    
        except Exception as e:
            print(f"❌ Erro ao adicionar vídeos exemplo: {e}")

    # interfaces de usuário
    
    def fazer_login(self):
        """Interface para login do usuário"""
        print("\n" + "="*40)
        print("🎯 ENTRAR NA CONTA")
        print("="*40)
        
        try:
            email = input("📧 Email: ").strip()
            senha = input("🔒 Senha: ")
            
            usuario = self.buscar_usuario_por_email(email)
            if usuario and usuario['senha'] == senha:
                self.usuario_logado = usuario
                if self.is_admin():
                    print(f"\n👑 Bem-vindo, Administrador {usuario['nome_real']}!")
                else:
                    print(f"\n✅ Bem-vinda de volta, {usuario['nome_real']}!")
                time.sleep(1)
                return True
            
            print("\n❌ Email ou senha incorretos!")
            time.sleep(1)
            return False
            
        except Exception as e:
            print(f"❌ Erro durante login: {e}")
            return False

    def fazer_cadastro(self):
        """Interface para cadastro de novo usuário"""
        print("\n" + "="*40)
        print("🌟 CRIAR NOVA CONTA")
        print("="*40)
        
        try:
            # validação de email
            while True:
                email = input("📧 Email (@gmail.com): ").strip()
                if not self.validar_email(email):
                    print("❌ Email inválido! Use um email @gmail.com")
                    continue
                break
            
            # validação de senha
            while True:
                senha = input("🔒 Senha (mínimo 6 letras/números): ")
                valida, mensagem = self.validar_senha(senha)
                if valida:
                    break
                print(f"❌ {mensagem}")
            
            # validação de username
            while True:
                username = input("👤 Nome de usuário: ").strip()
                if not username:
                    print("❌ Nome de usuário não pode ficar vazio!")
                    continue
                break
            
            # validação de nome real
            while True:
                nome_real = input("👋 Seu nome real: ").strip()
                if not nome_real:
                    print("❌ Nome real não pode ficar vazio!")
                    continue
                break
            
            # validação de tipo de usuário
            while True:
                tipo = input("⚽ Você é jogadora ou torcedora? ").strip().lower()
                if tipo in ['jogadora', 'torcedora']:
                    break
                print("❌ Digite 'jogadora' ou 'torcedora'!")
            
            biografia = input("📝 Conte um pouco sobre você: ").strip()
            if not biografia:
                biografia = "Novo membro da comunidade do futebol feminino! 💪"
            
            # cria usuario
            novo_usuario = {
                'id': str(uuid.uuid4()),
                'email': email,
                'senha': senha,
                'username': username,
                'nome_real': nome_real,
                'tipo': tipo,
                'biografia': biografia
            }
            
            if self.criar_usuario(novo_usuario):
                self.usuario_logado = novo_usuario
                print(f"\n🎉 Conta criada com sucesso! Bem-vinda, {nome_real}!")
                time.sleep(1)
                return True
            else:
                print("❌ Erro ao criar conta!")
                return False
                
        except Exception as e:
            print(f"❌ Erro durante cadastro: {e}")
            return False

    def postar_video(self):
        # interface para postar novo vídeo
        print("\n" + "="*40)
        print("🎥 POSTAR NOVO VÍDEO")
        print("="*40)
        
        try:
            titulo = input("Título do vídeo: ").strip()
            descricao = input("Descrição: ").strip()
            link = input("Link do vídeo: ").strip()
            
            # valida dados
            valido, mensagem = self.validar_dados_video(titulo, descricao, link)
            if not valido:
                print(f"❌ {mensagem}")
                return
            
            # criando videos
            novo_video = {
                'id': str(uuid.uuid4()),
                'titulo': titulo,
                'descricao': descricao,
                'autor': self.usuario_logado['username'],
                'link': link,
                'visualizacoes': 0,
                'likes': 0,
                'curtidas': [],
                'comentarios': []
            }
            
            if self.criar_video(novo_video):
                print("✅ Vídeo postado com sucesso!")
            else:
                print("❌ Erro ao postar vídeo!")
                
        except Exception as e:
            print(f"❌ Erro ao postar vídeo: {e}")

    def gerenciar_videos_usuario(self):
        # interface para gerenciar vídeos do usuário logado
        print("\n" + "="*40)
        print("📹 MEUS VÍDEOS")
        print("="*40)
        
        try:
            meus_videos = self.buscar_videos_por_autor(self.usuario_logado['username'])
            
            if not meus_videos:
                print("📺 Você ainda não postou nenhum vídeo.")
                return
            
            for i, video in enumerate(meus_videos, 1):
                print(f"{i}. {video['titulo']} - {video['likes']} ❤️")
            
            print(f"\n{len(meus_videos) + 1}. ↩️ Voltar")
            
            escolha = int(input("\n👉 Escolha um vídeo para gerenciar: "))
            
            if 1 <= escolha <= len(meus_videos):
                video = meus_videos[escolha - 1]
                self.menu_gerenciar_video(video)
            elif escolha == len(meus_videos) + 1:
                return
            else:
                print("❌ Opção inválida!")
                
        except (ValueError, IndexError):
            print("❌ Opção inválida!")
        except Exception as e:
            print(f"❌ Erro ao gerenciar vídeos: {e}")

    def menu_gerenciar_video(self, video):
        # menu para gerenciar vídeo específico
        while True:
            print(f"\n📹 Gerenciando: {video['titulo']}")
            print("1. ✏️ Editar vídeo")
            print("2. 🗑️ Excluir vídeo")
            print("3. 💬 Gerenciar comentários")
            print("4. ↩️ Voltar")
            
            try:
                escolha = int(input("👉 Escolha uma opção: "))
                
                if escolha == 1:
                    self.editar_video(video)
                    break
                elif escolha == 2:
                    if self.excluir_video(video['id']):
                        print("✅ Vídeo excluído com sucesso!")
                    else:
                        print("❌ Erro ao excluir vídeo!")
                    break
                elif escolha == 3:
                    self.gerenciar_comentarios_video(video)
                elif escolha == 4:
                    break
                else:
                    print("❌ Opção inválida!")
                    
            except ValueError:
                print("❌ Por favor, digite apenas números!")
            except Exception as e:
                print(f"❌ Erro: {e}")

    def gerenciar_comentarios_video(self, video):
        # gerencia comentários de um vídeo
        try:
            comentarios = video.get('comentarios', [])
            
            if not comentarios:
                print("\n💬 Nenhum comentário para gerenciar.")
                return
            
            print(f"\n💬 COMENTÁRIOS EM: {video['titulo']}")
            print("="*50)
            
            for i, comentario in enumerate(comentarios, 1):
                usuario = self.buscar_usuario_por_id(comentario.get('usuario_id'))
                username = usuario['username'] if usuario else 'desconhecido'
                print(f"{i}. 👤 @{username}: {comentario['comentario']}")
                print("-" * 50)
            
            print(f"{len(comentarios) + 1}. ↩️ Voltar")
            
            escolha = int(input("\n👉 Escolha um comentário para gerenciar: "))
            
            if 1 <= escolha <= len(comentarios):
                comentario = comentarios[escolha - 1]
                self.menu_gerenciar_comentario(video, comentario, escolha - 1)
            elif escolha == len(comentarios) + 1:
                return
            else:
                print("❌ Opção inválida!")
                
        except (ValueError, IndexError):
            print("❌ Opção inválida!")
        except Exception as e:
            print(f"❌ Erro ao gerenciar comentários: {e}")

    def menu_gerenciar_comentario(self, video, comentario, indice_comentario):
        # menu para gerenciar um comentário específico
        while True:
            usuario = self.buscar_usuario_por_id(comentario.get('usuario_id'))
            username = usuario['username'] if usuario else 'desconhecido'
            
            print(f"\n💬 Gerenciando comentário de @{username}:")
            print(f"   '{comentario['comentario']}'")
            print("\n1. 🗑️ Excluir comentário")
            print("2. ↩️ Voltar")
            
            try:
                escolha = int(input("👉 Escolha uma opção: "))
                
                if escolha == 1:
                    # remove o comentário
                    video['comentarios'].pop(indice_comentario)
                    self.salvar_videos()
                    print("✅ Comentário excluído com sucesso!")
                    break
                elif escolha == 2:
                    break
                else:
                    print("❌ Opção inválida!")
                    
            except ValueError:
                print("❌ Por favor, digite apenas números!")
            except Exception as e:
                print(f"❌ Erro ao gerenciar comentário: {e}")

    def editar_video(self, video):
        """Interface para editar vídeo existente"""
        try:
            print(f"\n✏️ Editando: {video['titulo']}")
            novoTitulo = input("Novo título (Enter para manter atual): ").strip()
            novaDescricao = input("Nova descrição (Enter para manter atual): ").strip()
            novoLink = input("Novo link (Enter para manter atual): ").strip()
            
            # prepara dados atualizados
            dados_atualizados = video.copy()
            if novoTitulo:
                dados_atualizados['titulo'] = novoTitulo
            if novaDescricao:
                dados_atualizados['descricao'] = novaDescricao
            if novoLink:
                dados_atualizados['link'] = novoLink
            
            if self.atualizar_video(video['id'], dados_atualizados):
                print("✅ Vídeo atualizado com sucesso!")
            else:
                print("❌ Erro ao atualizar vídeo!")
                
        except Exception as e:
            print(f"❌ Erro ao editar vídeo: {e}")

    def excluir_conta(self):
        """Interface para excluir conta do usuário"""
        print("\n" + "="*40)
        print("🗑️ EXCLUIR CONTA")
        print("="*40)
        
        try:
            confirmacao = input("⚠️  Tem certeza que deseja excluir sua conta? (s/n): ").strip().lower()
            
            if confirmacao == 's':
                if self.excluir_usuario(self.usuario_logado['email']):
                    print("✅ Conta excluída com sucesso!")
                    return True
                else:
                    print("❌ Erro ao excluir conta!")
            else:
                print("✅ Operação cancelada.")
                
        except Exception as e:
            print(f"❌ Erro ao excluir conta: {e}")
        
        return False

    # admin funcoes
    
    def gerar_relatorio_estatisticas(self):
        # gera relatório de estatísticas do sistema (apenas admin)
        if not self.is_admin():
            print("❌ Acesso negado! Apenas administradores podem ver estatísticas.")
            return
            
        try:
            print("\n" + "="*50)
            print("📊 RELATÓRIO DE ESTATÍSTICAS - ADMIN")
            print("="*50)
            
            # estatísticas de usuários
            total_usuarios = len(self.usuarios)
            jogadoras = len([u for u in self.usuarios if u['tipo'] == 'jogadora'])
            torcedoras = len([u for u in self.usuarios if u['tipo'] == 'torcedora'])
            admins = len([u for u in self.usuarios if u['tipo'] == 'admin'])
            
            print(f"👥 TOTAL DE USUÁRIOS: {total_usuarios}")
            print(f"⚽ JOGADORAS: {jogadoras}")
            print(f"💜 TORCEDORAS: {torcedoras}")
            print(f"👑 ADMINISTRADORES: {admins}")
            print("-" * 50)
            
            # estatísticas de vídeos
            total_videos = len(self.videos)
            total_visualizacoes = sum(v.get('visualizacoes', 0) for v in self.videos)
            total_curtidas = sum(v.get('likes', 0) for v in self.videos)
            total_comentarios = sum(len(v.get('comentarios', [])) for v in self.videos)
            
            print(f"📹 TOTAL DE VÍDEOS: {total_videos}")
            print(f"👁️  TOTAL DE VISUALIZAÇÕES: {total_visualizacoes}")
            print(f"❤️  TOTAL DE CURTIDAS: {total_curtidas}")
            print(f"💬 TOTAL DE COMENTÁRIOS: {total_comentarios}")
            print("-" * 50)
            
            # video +famoso
            if self.videos:
                video_mais_popular = max(self.videos, key=lambda x: x.get('likes', 0))
                print(f"🎬 VÍDEO MAIS POPULAR: {video_mais_popular['titulo']}")
                print(f"   👤 Autor: @{video_mais_popular['autor']}")
                print(f"   ❤️  Curtidas: {video_mais_popular.get('likes', 0)}")
                print(f"   👁️  Visualizações: {video_mais_popular.get('visualizacoes', 0)}")
            
            print("=" * 50)
            
        except Exception as e:
            print(f"❌ Erro ao gerar relatório: {e}")
        
        input("\n⏎ Pressione Enter para voltar...")

    def listar_usuarios_admin(self):
        # lista todos os usuários
        if not self.is_admin():
            print("❌ Acesso negado! Apenas administradores podem listar usuários.")
            return
            
        try:
            print("\n" + "="*60)
            print("👥 LISTA DE USUÁRIOS - ADMIN")
            print("="*60)
            
            for i, usuario in enumerate(self.usuarios, 1):
                tipo_icon = "👑" if usuario['tipo'] == 'admin' else "⚽" if usuario['tipo'] == 'jogadora' else "💜"
                print(f"{i}. {tipo_icon} @{usuario['username']} - {usuario['nome_real']}")
                print(f"   📧 {usuario['email']} | 👤 {usuario['tipo'].capitalize()}")
                print(f"   📝 {usuario['biografia']}")
                print("-" * 60)
            
            if not self.usuarios:
                print("Nenhum usuário cadastrado.")
                return
                
            # outras opcoes
            print("\n🔧 Opções Administrativas:")
            print("1. 🔍 Ver detalhes de um usuário")
            print("2. 🗑️  Excluir usuário")
            print("3. ↩️ Voltar")
            
            escolha = int(input("\n👉 Escolha uma opção: "))
            
            if escolha == 1:
                self.ver_detalhes_usuario_admin()
            elif escolha == 2:
                self.excluir_usuario_admin()
            elif escolha == 3:
                return
            else:
                print("❌ Opção inválida!")
                
        except (ValueError, IndexError):
            print("❌ Opção inválida!")
        except Exception as e:
            print(f"❌ Erro ao listar usuários: {e}")

    def ver_detalhes_usuario_admin(self):
        # exibe detalhes do usuário
        try:
            indice = int(input("👉 Digite o número do usuário para ver detalhes: ")) - 1
            
            if 0 <= indice < len(self.usuarios):
                usuario = self.usuarios[indice]
                print("\n" + "="*50)
                print("👤 DETALHES DO USUÁRIO - ADMIN")
                print("="*50)
                print(f"🆔 ID: {usuario['id']}")
                print(f"👤 Nome de usuário: @{usuario['username']}")
                print(f"👋 Nome real: {usuario['nome_real']}")
                print(f"📧 Email: {usuario['email']}")
                print(f"👤 Tipo: {usuario['tipo'].capitalize()}")
                print(f"📝 Biografia: {usuario['biografia']}")
                
                # dados usuário
                videos_usuario = self.buscar_videos_por_autor(usuario['username'])
                total_likes = sum(video.get('likes', 0) for video in videos_usuario)
                total_comentarios = sum(len(video.get('comentarios', [])) for video in videos_usuario)
                
                print(f"📹 Vídeos postados: {len(videos_usuario)}")
                print(f"❤️  Total de curtidas recebidas: {total_likes}")
                print(f"💬 Total de comentários recebidos: {total_comentarios}")
                print("="*50)
            else:
                print("❌ Índice inválido!")
                
        except (ValueError, IndexError):
            print("❌ Opção inválida!")
        except Exception as e:
            print(f"❌ Erro ao ver detalhes: {e}")
        
        input("\n⏎ Pressione Enter para voltar...")

    def excluir_usuario_admin(self):
        #exclui usuario
        try:
            indice = int(input("👉 Digite o número do usuário para excluir: ")) - 1
            
            if 0 <= indice < len(self.usuarios):
                usuario = self.usuarios[indice]
                
                # admin nao pode se matar
                if usuario['email'] == self.usuario_logado['email']:
                    print("❌ Você não pode excluir sua própria conta!")
                    return
                
                confirmacao = input(f"⚠️  Tem certeza que deseja excluir o usuário @{usuario['username']}? (s/n): ").strip().lower()
                
                if confirmacao == 's':
                    if self.excluir_usuario(usuario['email']):
                        print("✅ Usuário excluído com sucesso!")
                    else:
                        print("❌ Erro ao excluir usuário!")
                else:
                    print("✅ Operação cancelada.")
            else:
                print("❌ Índice inválido!")
                
        except (ValueError, IndexError):
            print("❌ Opção inválida!")
        except Exception as e:
            print(f"❌ Erro ao excluir usuário: {e}")

    def listar_videos_admin(self):
        # lista dos videos
        if not self.is_admin():
            print("❌ Acesso negado! Apenas administradores podem listar vídeos.")
            return
            
        try:
            print("\n" + "="*70)
            print("📹 LISTA DE VÍDEOS - ADMIN")
            print("="*70)
            
            for i, video in enumerate(self.videos, 1):
                print(f"{i}. {video['titulo']}")
                print(f"   👤 Por: @{video['autor']}")
                print(f"   📝 {video['descricao']}")
                print(f"   👁️  {video['visualizacoes']} views | ❤️  {video['likes']} curtidas")
                print(f"   💬 {len(video.get('comentarios', []))} comentários")
                print(f"   🔗 {video['link']}")
                print("-" * 70)
            
            if not self.videos:
                print("Nenhum vídeo postado.")
                return
                
            # outras opcoes
            print("\n🔧 Opções Administrativas:")
            print("1. 🗑️  Excluir vídeo")
            print("2. 💬 Gerenciar comentários do vídeo")
            print("3. ↩️ Voltar")
            
            escolha = int(input("\n👉 Escolha uma opção: "))
            
            if escolha == 1:
                self.excluir_video_admin()
            elif escolha == 2:
                self.gerenciar_comentarios_video_admin()
            elif escolha == 3:
                return
            else:
                print("❌ Opção inválida!")
                
        except (ValueError, IndexError):
            print("❌ Opção inválida!")
        except Exception as e:
            print(f"❌ Erro ao listar vídeos: {e}")

    def excluir_video_admin(self):
        # exclui vídeo do sistema
        try:
            indice = int(input("👉 Digite o número do vídeo para excluir: ")) - 1
            
            if 0 <= indice < len(self.videos):
                video = self.videos[indice]
                
                confirmacao = input(f"⚠️  Tem certeza que deseja excluir o vídeo '{video['titulo']}'? (s/n): ").strip().lower()
                
                if confirmacao == 's':
                    if self.excluir_video(video['id']):
                        print("✅ Vídeo excluído com sucesso!")
                    else:
                        print("❌ Erro ao excluir vídeo!")
                else:
                    print("✅ Operação cancelada.")
            else:
                print("❌ Índice inválido!")
                
        except (ValueError, IndexError):
            print("❌ Opção inválida!")
        except Exception as e:
            print(f"❌ Erro ao excluir vídeo: {e}")

    def gerenciar_comentarios_video_admin(self):
        # gerencia comentários
        try:
            indice = int(input("👉 Digite o número do vídeo para gerenciar comentários: ")) - 1
            
            if 0 <= indice < len(self.videos):
                video = self.videos[indice]
                self.gerenciar_comentarios_video(video)
            else:
                print("❌ Índice inválido!")
                
        except (ValueError, IndexError):
            print("❌ Opção inválida!")
        except Exception as e:
            print(f"❌ Erro ao gerenciar comentários: {e}")

    def gerar_relatorio_atividades(self):
        # acoes recentes
        if not self.is_admin():
            print("❌ Acesso negado! Apenas administradores podem ver relatórios.")
            return
            
        try:
            print("\n" + "="*50)
            print("📈 RELATÓRIO DE ATIVIDADES - ADMIN")
            print("="*50)
            
            # ultimas 20 atividades
            atividades_recentes = sorted(self.curtidas, key=lambda x: x.get('data', ''), reverse=True)[:20]
            
            if not atividades_recentes:
                print("Nenhuma atividade registrada ainda.")
            else:
                print("🕒 ATIVIDADES RECENTES:")
                print("-" * 50)
                
                for atividade in atividades_recentes:
                    usuario = self.buscar_usuario_por_id(atividade.get('usuario_id'))
                    username = usuario['username'] if usuario else 'desconhecido'
                    
                    if atividade['tipo'] == 'curtida':
                        video = self.buscar_video_por_id(atividade.get('video_id'))
                        titulo_video = video['titulo'] if video else 'vídeo não encontrado'
                        print(f"❤️  @{username} curtiu: '{titulo_video}'")
                        print(f"   📅 {atividade.get('data', 'data desconhecida')}")
                    elif atividade['tipo'] == 'comentario':
                        video = self.buscar_video_por_id(atividade.get('video_id'))
                        titulo_video = video['titulo'] if video else 'vídeo não encontrado'
                        print(f"💬 @{username} comentou em: '{titulo_video}'")
                        print(f"   💭 '{atividade.get('comentario', '')}'")
                        print(f"   📅 {atividade.get('data', 'data desconhecida')}")
                    print("-" * 50)
            
            print("=" * 50)
            
        except Exception as e:
            print(f"❌ Erro ao gerar relatório de atividades: {e}")
        
        input("\n⏎ Pressione Enter para voltar...")

    def menu_administrativo(self):
        """Menu com funcionalidades administrativas (apenas admin)"""
        if not self.is_admin():
            print("❌ Acesso negado! Apenas administradores podem acessar este menu.")
            return
            
        while True:
            print("\n" + "="*40)
            print("🔧 MENU ADMINISTRATIVO")
            print("="*40)
            print("1. 📊 Ver estatísticas do sistema")
            print("2. 👥 Gerenciar usuários")
            print("3. 📹 Gerenciar vídeos")
            print("4. 📈 Relatório de atividades")
            print("5. ↩️ Voltar ao menu principal")
            print("="*40)
            
            try:
                escolha = int(input("👉 Escolha uma opção: "))
                
                if escolha == 1:
                    self.gerar_relatorio_estatisticas()
                elif escolha == 2:
                    self.listar_usuarios_admin()
                elif escolha == 3:
                    self.listar_videos_admin()
                elif escolha == 4:
                    self.gerar_relatorio_atividades()
                elif escolha == 5:
                    break
                else:
                    print("❌ Opção inválida!")
                    
            except ValueError:
                print("❌ Por favor, digite apenas números!")
            except Exception as e:
                print(f"❌ Erro no menu administrativo: {e}")
    
    # usuario funcoes
    
    def ver_meu_perfil(self):
        # perfil do usuario
        print("\n" + "="*50)
        
        if self.is_admin():
            print("👑 MEU PERFIL (ADMINISTRADOR)")
        else:
            print("👤 MEU PERFIL")
            
        print("="*50)
        print(f"👤 Nome de usuário: @{self.usuario_logado['username']}")
        print(f"👋 Nome real: {self.usuario_logado['nome_real']}")
        print(f"📧 Email: {self.usuario_logado['email']}")
        print(f"⚽ Tipo: {self.usuario_logado['tipo'].capitalize()}")
        print(f"📝 Biografia: {self.usuario_logado['biografia']}")
        print("="*50)
        
        input("\n⏎ Pressione Enter para voltar...")

    def editar_perfil(self):
        # editar usuario
        print("\n" + "="*40)
        print("✏️ EDITAR PERFIL")
        print("="*40)
        
        try:
            print("\n📋 O que você quer editar?")
            print("1. 👤 Nome de usuário")
            print("2. 👋 Nome real")
            print("3. 📝 Biografia")
            print("4. 🔒 Senha")
            print("5. ↩️ Voltar ao menu")
            
            escolha_editar = int(input("\n👉 Escolha uma opção: "))
            
            # guarda username antigo para propagar mudanças nos vídeos
            antigos = self.usuario_logado.copy()
            antigos_username = antigos.get('username')

            novos_dados = self.usuario_logado.copy()
            
            if escolha_editar == 1:
                novo_username = input("👤 Novo nome de usuário: ").strip()
                if novo_username:
                    novos_dados['username'] = novo_username
                else:
                    print("❌ Nome de usuário não pode ficar vazio!")
                    return
                    
            elif escolha_editar == 2:
                novo_nome = input("👋 Novo nome real: ").strip()
                if novo_nome:
                    novos_dados['nome_real'] = novo_nome
                else:
                    print("❌ Nome real não pode ficar vazio!")
                    return
                    
            elif escolha_editar == 3:
                nova_biografia = input("📝 Nova biografia: ").strip()
                novos_dados['biografia'] = nova_biografia if nova_biografia else "Amante do futebol feminino! 💪"
                
            elif escolha_editar == 4:
                while True:
                    nova_senha = input("🔒 Nova senha (mínimo 6 caracteres): ")
                    valida, mensagem = self.validar_senha(nova_senha)
                    if valida:
                        novos_dados['senha'] = nova_senha
                        break
                    print(f"❌ {mensagem}")
                    
            elif escolha_editar == 5:
                return
            else:
                print("❌ Opção inválida!")
                return
            
            if self.atualizar_usuario(self.usuario_logado['email'], novos_dados):
                # se o username mudou, propagar para os vídeos do autor
                novo_username = novos_dados.get('username')
                if novo_username and novo_username != antigos_username:
                    for video in self.videos:
                        if video.get('autor') == antigos_username:
                            video['autor'] = novo_username
                    # salva videos atualizados
                    self.salvar_videos()

                print("✅ Perfil atualizado com sucesso!")
            else:
                print("❌ Erro ao atualizar perfil!")
                
        except ValueError:
            print("❌ Por favor, digite apenas números!")
        except Exception as e:
            print(f"❌ Erro ao editar perfil: {e}")

    def ver_videos(self):
        # interface para ver videos
        if not self.videos:
            print("\n📺 Nenhum vídeo ainda. Seja a primeira a postar!")
            input("\n⏎ Pressione Enter para voltar...")
            return
        
        indice_atual = 0
        
        while True:
            video = self.videos[indice_atual]
            
            print("\n" + "="*60)
            print("📺 FEED DE VÍDEOS")
            print("="*60)
            print(f"🎬 Vídeo {indice_atual + 1} de {len(self.videos)}")
            print("="*60)
            print(f"📌 Título: {video['titulo']}")
            print(f"📝 Descrição: {video['descricao']}")
            print(f"👤 Por: @{video['autor']}")
            print(f"🔗 Link: {video['link']}")
            print(f"👁️  {video['visualizacoes']} visualizações")
            print(f"❤️  {video['likes']} curtidas")
            print("="*60)
            
            print("\n🎮 Navegação:")
            if indice_atual > 0:
                print("1. ⬅️  Vídeo anterior")
            if indice_atual < len(self.videos) - 1:
                print("2. ➡️  Próximo vídeo")
            print("3. 👤 Ver perfil de @" + video['autor'])
            print("4. ❤️ Curtir este vídeo")
            print("5. 💬 Comentar neste vídeo")
            print("6. 👀 Ver comentários")
            print("7. ↩️  Voltar ao menu")
            
            try:
                escolha = int(input("\n👉 Escolha uma opção: "))
                
                if escolha == 1 and indice_atual > 0:
                    indice_atual -= 1
                elif escolha == 2 and indice_atual < len(self.videos) - 1:
                    indice_atual += 1
                elif escolha == 3:
                    autor = next((u for u in self.usuarios if u['username'] == video['autor']), None)
                    if autor:
                        self.ver_perfil_autor(autor['id'])
                    else:
                        print("❌ Autor não encontrado!")
                elif escolha == 4:
                    self.curtir_video(indice_atual)
                elif escolha == 5:
                    self.comentar_video(indice_atual)
                elif escolha == 6:
                    self.ver_comentarios_video(indice_atual)
                elif escolha == 7:
                    break
                else:
                    print("❌ Opção inválida!")

            except ValueError:
                print("❌ Por favor, digite apenas números!")
            except Exception as e:
                print(f"❌ Erro ao ver vídeos: {e}")

    def curtir_video(self, indice_video):
        # curtida no video
        try:
            video = self.videos[indice_video]
            user_id = self.usuario_logado.get('id')
            video_id = video.get('id')
            
            if not video_id:
                video_id = str(uuid.uuid4())
                video['id'] = video_id
                self.salvar_videos()
            
            if 'curtidas' not in video:
                video['curtidas'] = []
            
            if user_id not in video['curtidas']:
                video['curtidas'].append(user_id)
                video['likes'] += 1
                self.salvar_videos()
                
                registro = {
                    "tipo": "curtida",
                    "usuario_id": user_id,
                    "video_id": video_id,
                    "data": time.strftime("%Y-%m-%d %H:%M:%S")
                }
                self.curtidas.append(registro)
                self.salvar_curtidas()
                
                print("❤️ Você curtiu este vídeo!")
            else:
                print("❌ Você já curtiu este vídeo.")
                
        except Exception as e:
            print(f"❌ Erro ao curtir vídeo: {e}")

    def comentar_video(self, indice_video):
        # comentario no video
        try:
            comentario = input("💬 Escreva seu comentário: ").strip()
            if comentario:
                if 'comentarios' not in self.videos[indice_video]:
                    self.videos[indice_video]['comentarios'] = []
                
                user_id = self.usuario_logado.get('id')
                video = self.videos[indice_video]
                video_id = video.get('id')
                
                if not video_id:
                    video_id = str(uuid.uuid4())
                    video['id'] = video_id
                    self.salvar_videos()
                
                novo_comentario = {
                    'usuario_id': user_id,
                    'comentario': comentario
                }
                self.videos[indice_video]['comentarios'].append(novo_comentario)
                self.salvar_videos()

                registro = {
                    "tipo": "comentario",
                    "usuario_id": user_id,
                    "video_id": video_id,
                    "comentario": comentario,
                    "data": time.strftime("%Y-%m-%d %H:%M:%S")
                }
                
                self.curtidas.append(registro)
                self.salvar_curtidas()

                print("✅ Comentário adicionado!")
            else:
                print("❌ Comentário vazio não foi adicionado.")
                
        except Exception as e:
            print(f"❌ Erro ao comentar vídeo: {e}")

    def ver_comentarios_video(self, indice_video):
        # ver comentarios do video
        try:
            comentarios = self.videos[indice_video].get('comentarios', [])
            if not comentarios:
                print("\n💬 Nenhum comentário ainda. Seja a primeira a comentar!")
            else:
                print("\n" + "="*40)
                print("💬 COMENTÁRIOS")
                print("="*40)
                for c in comentarios:
                    usuario = self.buscar_usuario_por_id(c.get('usuario_id'))
                    username = usuario['username'] if usuario else 'desconhecido'
                    print(f"👤 @{username}: {c['comentario']}")
                    print("-"*40)
        
        except Exception as e:
            print(f"❌ Erro ao ver comentários: {e}")
        
        input("\n⏎ Pressione Enter para voltar...")

    def buscar_usuario_por_id(self, user_id):
        """
        Busca usuário por ID
        Args:
            user_id: ID do usuário
        Returns:
            dict: Dados do usuário ou None
        """
        try:
            for usuario in self.usuarios:
                if usuario.get('id') == user_id:
                    return usuario
            return None
        except Exception as e:
            print(f"❌ Erro ao buscar usuário por ID: {e}")
            return None

    def buscar_video_por_id(self, video_id):
        """
        Busca vídeo por ID
        Args:
            video_id: ID do vídeo
        Returns:
            dict: Dados do vídeo ou None
        """
        try:
            for video in self.videos:
                if video.get('id') == video_id:
                    return video
            return None
        except Exception as e:
            print(f"❌ Erro ao buscar vídeo por ID: {e}")
            return None

    def ver_perfil_autor(self, id_autor):
        # ver perfil do autor
        try:
            autor = self.buscar_usuario_por_id(id_autor)
            if autor:
                print("\n" + "="*50)
                print("👤 PERFIL DO AUTOR")
                print("="*50)
                print(f"👤 Nome de usuário: @{autor['username']}")
                print(f"👋 Nome real: {autor['nome_real']}")
                print(f"⚽ Tipo: {autor['tipo'].capitalize()}")
                print(f"📝 Biografia: {autor['biografia']}")
                
                # autor dados
                videos_autor = self.buscar_videos_por_autor(autor['username'])
                print(f"📹 Vídeos postados: {len(videos_autor)}")
                total_likes = sum(video.get('likes', 0) for video in videos_autor)
                print(f"❤️  Total de curtidas: {total_likes}")
                print("="*50)
            else:
                print("❌ Autor não encontrado!")
                
        except Exception as e:
            print(f"❌ Erro ao ver perfil do autor: {e}")
        
        input("\n⏎ Pressione Enter para voltar...")

    # telas e menus principais
    
    def tela_inicial(self):
        """Tela inicial do sistema

        Nota: esta versão antiga foi removida em favor da implementação
        que retorna strings compatíveis com o loop principal (ver versão
        final de `tela_inicial` mais abaixo). A definição original foi
        mantida posteriormente no arquivo; esta ocorrência antiga foi
        removida para evitar ambiguidade.
        """
        # implementação antiga removida (mantida versão final abaixo)
        pass

    def menu_principal(self):
        # menu principal do sistema
        while self.usuario_logado:
            print("\n" + "="*40)
            print("🏠 MENU PRINCIPAL")
            print("="*40)
            
            # ola para usuario
            if self.is_admin():
                print(f"👑 Olá, Administrador {self.usuario_logado['nome_real']}!")
            else:
                print(f"👋 Olá, {self.usuario_logado['nome_real']}!")
                
            print("="*40)
            print("1. 👤 Meu perfil")
            print("2. 📺 Ver vídeos")
            print("3. 🎥 Postar vídeo")
            print("4. 📹 Gerenciar meus vídeos")
            print("5. ✏️ Editar perfil")
            print("6. 🗑️ Excluir minha conta")
            
            # apenas para admin
            if self.is_admin():
                print("7. 🔧 Menu administrativo")
                print("8. 🚪 Sair da conta")
                print("9. ❌ Sair do programa")
            else:
                print("7. 🚪 Sair da conta")
                print("8. ❌ Sair do programa")
                
            print("="*40)
            
            try:
                escolha = int(input("👉 Escolha uma opção: "))
                
                if escolha == 1:
                    self.ver_meu_perfil()
                elif escolha == 2:
                    self.ver_videos()
                elif escolha == 3:
                    self.postar_video()
                elif escolha == 4:
                    self.gerenciar_videos_usuario()
                elif escolha == 5:
                    self.editar_perfil()
                elif escolha == 6:
                    if self.excluir_conta():
                        return "sair_conta"  # volta para tela inicial
                
                #navagacao admin
                elif self.is_admin():
                    if escolha == 7:
                        self.menu_administrativo()
                    elif escolha == 8:
                        if self.sair_da_conta():
                            return "sair_conta"  # volta para tela inicial
                    elif escolha == 9:
                        if self.sair_do_programa():
                            return "sair_programa"  # sai do programa
                    else:
                        print("❌ Opção inválida!")
                
                # navegacao usuario comum
                else:
                    if escolha == 7:
                        if self.sair_da_conta():
                            return "sair_conta"  # volta para tela inicial
                    elif escolha == 8:
                        if self.sair_do_programa():
                            return "sair_programa"  # sai do programa
                    else:
                        print("❌ Opção inválida!")
            
            except ValueError:
                print("❌ Por favor, digite apenas números!")
            except Exception as e:
                print(f"❌ Erro no menu: {e}")
        
        return "sair_conta"

    def sair_da_conta(self):
        #sai da conta
        print("👋 Saindo da sua conta...")
        self.usuario_logado = None
        time.sleep(1)
        return True

    def sair_do_programa(self):
        #sai do programa
        print("👋 Obrigado por usar a Rede Social do Futebol Feminino!")
        print("Até logo! 👋")
        return True

    def tela_inicial(self):
        #menu inicial
        while True:
            print("\n" + "="*40)
            print("⚽ REDE SOCIAL DO FUTEBOL FEMININO")
            print("="*40)
            print("1. Entrar na minha conta")
            print("2. Criar nova conta")
            print("3. Sair do programa")
            print("="*40)
            
            try:
                escolha = int(input("👉 Escolha uma opção: "))
                
                if escolha == 1:
                    if self.fazer_login():
                        return "menu_principal"  
                elif escolha == 2:
                    self.fazer_cadastro()
                    return "menu_principal" 
                elif escolha == 3:
                    print("👋 Até logo! Volte sempre!")
                    return "sair_programa"  
                else:
                    print("❌ Opção inválida! Escolha 1, 2 ou 3.")
            
            except ValueError:
                print("❌ Por favor, digite apenas números!")
            except Exception as e:
                print(f"❌ Erro inesperado: {e}")

def main():
    # main do programa
    try:
        print("⚽ Iniciando Rede Social do Futebol Feminino...")
        time.sleep(1)
        rede_social = RedeSocialFutebolFeminino()
        
        estado = "tela_inicial"
        
        while True:
            if estado == "tela_inicial":
                resultado = rede_social.tela_inicial()
                if resultado == "sair_programa":
                    break
                elif resultado == "menu_principal":
                    estado = "menu_principal"
            
            elif estado == "menu_principal":
                resultado = rede_social.menu_principal()
                if resultado == "sair_programa":
                    break
                elif resultado == "sair_conta":
                    estado = "tela_inicial"
        
        print("\n👋 Programa encerrado. Volte sempre!")
        
    except KeyboardInterrupt:
        print("\n\n👋 Programa interrompido pelo usuário. Até logo!")
    except Exception as e:
        print(f"\n❌ Erro crítico: {e}")
        print("O programa será encerrado.")

if __name__ == "__main__":
    main()