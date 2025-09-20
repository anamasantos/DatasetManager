from fasthtml.common import *

class Pages():
    def getHomePage(self):
        page = Html(
            Head(
                Link(rel="stylesheet", href="/CssFiles/home.css")
            ),
            Body(
                Titled("Ferramenta de gerenciamento de datasets", cls='titulo'),
                # Formulário de Login
                Form(
                    Fieldset(
                        P('Nome de Usuário:'),
                        Input(cls="char", id="userName", name="username", value="", placeholder='Deve conter ao menos 6 letras'),
                        P('Senha:'), 
                        Input(cls="char", id="passWord", name="password", 
                            placeholder="Digite sua senha",value="", type="password"),
                        Button("Login", type="submit")
                    ),
                    action="/validaUser", method="get",
                    onsubmit=(
                        "let user = document.getElementById('userName').value;"
                        "let pass = document.getElementById('passWord').value;"
                        # Username: pelo menos 6 letras, 1 maiúscula
                        "let regexUser = /^(?=.*[A-Z])[A-Za-z]{6,}$/;"
                        # Senha: pelo menos 6 caracteres, 1 maiúscula, 1 minúscula, 1 número
                        "let regexPass = /^(?=.*[a-z])(?=.*[A-Z])(?=.*[0-9]).{6,}$/;"
                        "if(!regexUser.test(user)){ alert('Nome de usuário inválido! Deve ter ao menos 6 letras e 1 maiúscula'); return false; }"
                        "if(!regexPass.test(pass)){ alert('Senha inválida! Deve ter ao menos 6 caracteres, 1 maiúscula, 1 minúscula e 1 número'); return false; }"
                        "return true;"
                    )
                ),
                # Formulário para redirecionar ao cadastro
                Form(
                    Fieldset(
                        Button("Criar usuário", type="submit")
                    ),
                    action="/criarUsuario", method="get"
                )
            )
        )
        return page

    
    def getCreateUserPage(self):
        page = Html(
            Head(
                Link(rel="stylesheet", href="/CssFiles/criacao.css")
            ),
            Body(
                Titled("Ferramenta de gerenciamento de datasets", cls="titulo"),
                Form(
                    Fieldset(
                        P('Nome de Usuário:'),
                        Input(cls="char", id="userName", name="username", value="", 
                            placeholder="Digite seu nome de usuário"),                        
                        P('Senha:'), 
                        Input(cls="char", id="passWord", name="password", value="",
                            placeholder="Digite sua senha", type="password"),
                        P('Email:'),
                        Input(cls="char", id="email", name="email", value="", 
                            placeholder="Digite um email para cadastro"),
                        P('Defina o nível de acesso do usuário:'),
                        Select(
                            Option("Visualizador", value='Visualizador'),
                            Option("Operador", value='Operador'),
                            Option("MainAdmin", value='MainAdmin'),
                            name='userLevel'
                        ),
                        Button("Criar Usuário", type="submit")
                    ),
                    action="/insereUserDb", method="post",
                    # Validação ao enviar o formulário
                    onsubmit=(
                        "let user = document.getElementById('userName').value;"
                        "let pass = document.getElementById('passWord').value;"
                        "let email = document.getElementById('email').value;"
                        # Username: pelo menos 6 letras, 1 maiúscula
                        "let regexUser = /^(?=.*[A-Z])[A-Za-z]{6,}$/;"
                        # Senha: pelo menos 6 caracteres, 1 maiúscula, 1 minúscula, 1 número
                        "let regexPass = /^(?=.*[a-z])(?=.*[A-Z])(?=.*[0-9]).{6,}$/;"
                        # Email: formato básico
                        "let regexEmail = /^[\\w\\.-]+@[\\w\\.-]+\\.\\w+$/;"
                        "if(!regexUser.test(user)){ alert('Nome de usuário inválido! Deve ter ao menos 6 letras e 1 maiúscula'); return false; }"
                        "if(!regexPass.test(pass)){ alert('Senha inválida! Deve ter ao menos 6 caracteres, 1 maiúscula, 1 minúscula e 1 número'); return false; }"
                        "if(!regexEmail.test(email)){ alert('Email inválido! Digite um email no formato correto, ex: usuario@dominio.com'); return false; }"
                        "return true;"
                    )
                ),
                # Formulário para voltar à página de login
                Form(
                    Fieldset(
                        Button("Voltar à página de login", type="submit")
                    ),
                    action="/", method="get"
                )
            )
        )
        return page
    
    def get_inicial_page(self, username):
        page = Html(
            Head(
                Link(rel="stylesheet", href="/CssFiles/home.css")
            ),
            Body(
                Nav(
                    Ul(
                        Li(
                            A("Início", href='#'),
                            Ul(  # Submenu
                                Li(A("Visão Geral", href='/inicio/visao-geral')),
                                Li(A("Novidades", href='/inicio/novidades')),
                                Li(A("Sobre", href='/inicio/sobre')),
                                cls="submenu"
                            ),
                            cls="dropdown"
                        ),
                        Li(A("Projetos", href='/projetos'),
                           Ul(  # Submenu
                                Li(A("Criar Projeto", href='/inicio/visao-geral')),
                                Li(A("Meus Projetos", href='/inicio/novidades')),
                                Li(A("Gerenciar projetos", href='/inicio/sobre')),
                                cls="submenu"
                            ),
                            cls="dropdown"
                           ),
                        Li(A("Dataset", href='/datasets'),
                           Ul(  # Submenu
                                Li(A("Criar Dataset", href='/inicio/visao-geral')),
                                Li(A("Gerenciar Datasets", href='/inicio/novidades')),
                                Li(A("Preparar Dataset", href='/inicio/sobre')),
                                cls="submenu"
                            ),
                            cls="dropdown"
                           ),
                        Li(
                            Span("Bem-vindo:"),
                            Br(),
                            Span(username),
                            cls="usuario-logado"
                        )
                    ), cls="menu"
                )
            )
        )

        return page