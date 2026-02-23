from flask import jsonify, request
from main import app, con

@app.route('/livros', methods=['GET'])
def livro():
    try:
        cursor = con.cursor()
        cursor.execute("SELECT codigo_livro, titulo, autor, ano_publicacao FROM livros")
        livros = cursor.fetchall()
        livros_list = []
        for livro in livros:
            livros_list.append({
                'id_livro':livro[0]
                , 'titulo':livro[1]
                ,'autor':livro[2]
                ,'ano_publicacao':livro[3]
            })
        return jsonify(mensagem='Lista de livros', livros=livros_list)
    except Exception as e:
        return jsonify({"mensagem":"Erro ao consultar banco de dados: {e}"}), 500
    finally:
        cursor.close()


@app.route('/criar_livro', methods=['POST'])
def criar_livro():
    try:

        dados = request.get_json()

        titulo = dados.get('titulo')
        autor = dados.get('autor')
        ano_publicacao = dados.get('ano_publicacao0')


        cur = con.cursor()

        cur.execute('select 1 from livro where titiulo = ?', (titulo,))
        if cur.fetchone():
            return jsonify({"error": "Livro ja cadastrado"})

        cur.execute('insert into livro (titulo, autor, ano_publicacao) values (?, ?, ?)',
                (titulo, autor, ano_publicacao))

        con.commit()
        return jsonify({"message": "Livro criado com sucesso",
                        'livro': {
                        "titulo": titulo,
                        "autor": autor,
                        "ano_publicacao": ano_publicacao
                                    }
                                    }), 201
    except Exception as e:
        return jsonify({"message": "Erro cadastrar o livro:"}), 500
    finally:
        cur.close()


@app.route('/editar_livro/<int:id>', methods=['PUT'])
def editar_livro(id):
    cur = con.cursor()
    cur.execute("select id_livro, titulo, autor, ano_publicacao from livro where id_livro = ?", (id,))
    tem_livro = cur.fetchone()

    if not tem_livro:
        cur.close()
        return jsonify({"message": "Livro não encontrado"}), 404
    dados = request.get_json()
    titulo = dados.get('titulo')
    autor = dados.get('autor')
    ano_publicacao = dados.get('ano_publicacao')

    cur.execute("update livro set titulo = ?, autor = ?, ano_publicacao = ? where id_livro = ?",
                (titulo, autor, ano_publicacao, id))

    con.commit()
    cur.close()

    return jsonify({"message": "Livro atualizado com sucesso",
                    "livro": {
                        "id_livro": id,
                        "titulo": titulo,
                        "autor": autor,
                        "ano_publicacao": ano_publicacao
                    }
                    })


@app.route('/deletar_livro/<int:id>', methods=['DELETE'])
def deletar_livro(id):
    cur = con.cursor()

    cur.execute('select id_livro from livro where id_livro = ?', (id,))

    if not cur.fetchone():
        cur.close()
        return jsonify({"error": "Livro não encontrado"}), 404

    cur.execute("delete from livro where id_livro = ?", (id,))
    con.commit()
    cur.close()

    return jsonify({"message": "Livro deletado com sucesso", 'id_livro': id})


@app.route('/criar_usuario', methods=['POST'])
def criar_usuario():
    try:
        dados = request.get_json()

        usuario = dados.get('usuario')
        senha = dados.get('senha')

        cur = con.cursor()

        cur.execute('select 1 from usuario where usuario = ?', (usuario,))
        if cur.fetchone():
            return jsonify({"message": "Usuário já cadastrado"}), 400

        cur.execute('insert into usuario (usuario, senha ) values (?, ?)',
                    (usuario, senha))

        con.commit()
        return jsonify({"message": "Usuário criado com sucesso",
                        'usuario': {
                            "usuario": usuario,
                            "senha": senha,
                        }
                        }), 201

    except Exception as e:
        return jsonify({"message": "Erro cadastrar ao cadastrar o usuário:"}), 500
    finally:
        cur.close()

@app.route('/listar_usuario', methods=['GET'])
def listar_usuario():
        try:
                cursor = con.cursor()
                cursor.execute("SELECT id_usuario, usuario, senha FROM usuario")
                usuarios = cursor.fetchall()

                usuarios_list = []
                for usuario in usuarios:
                    usuarios_list.append({
                        'id_usuario': usuario[0],
                        'usuario': usuario[1],
                        'senha': usuario[2]
                    })

                return jsonify(mensagem='Lista de usuários', usuarios=usuarios_list)

        except Exception as e:
            return jsonify({"mensagem":"Erro ao consultar banco de dados: {e}"}), 500

        finally:
            cursor.close()

@app.route('/editar_usuario/<int:id>', methods=['PUT'])
def editar_usuario(id):
    cur = con.cursor()
    cur.execute(
        "SELECT ID_USUARIO FROM USUARIO WHERE ID_USUARIO = ?",
        (id,)
    )

    if not cur.fetchone():
        cur.close()
        return jsonify({"message": "Usuário não encontrado"}), 404

    dados = request.get_json()

    usuario = dados.get('usuario')
    senha = dados.get('senha')

    cur.execute(
        "UPDATE USUARIO SET USUARIO = ?, SENHA = ? WHERE ID_USUARIO = ?",
        (usuario, senha, id)
    )
    con.commit()
    cur.close()

    return jsonify({
        "message": "Usuário atualizado com sucesso",
        "usuario": {
            "id_usuario": id,
            "usuario": usuario
        }
    })


