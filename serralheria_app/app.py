import os
import shutil
from flask import Flask, render_template, request, jsonify

app = Flask(__name__, static_folder='static', template_folder='templates')

# Copiar imagens disponibilizadas pelo usuário para a pasta static/images
def prepare_assets():
    target_dir = os.path.join(app.static_folder, 'images')
    os.makedirs(target_dir, exist_ok=True)
    
    source_brain_dir = r"C:\Users\USER\.gemini\antigravity\brain\ac09b0f1-9d75-4127-a200-c9afc2330099\.user_uploaded"
    
    # Mapeamento exato das imagens reais enviadas pelo cliente
    image_mappings = {
        os.path.join(source_brain_dir, "media__1784768106715.jpg"): "logo.jpg",
        os.path.join(source_brain_dir, "media__1784768261193.jpg"): "trabalho_mesa.jpg",
        os.path.join(source_brain_dir, "media__1784768261200.jpg"): "trabalho_janela.jpg",
        os.path.join(source_brain_dir, "media__1784768261220.jpg"): "trabalho_suportes.jpg",
        os.path.join(source_brain_dir, "media__1784768261231.jpg"): "trabalho_portao.jpg",
        os.path.join(source_brain_dir, "media__1784768261243.jpg"): "trabalho_estufa.jpg",
    }
    
    for src, filename in image_mappings.items():
        if os.path.exists(src):
            dest = os.path.join(target_dir, filename)
            try:
                shutil.copy(src, dest)
                print(f"[ASSETS] Imagem real copiada: {filename}")
            except Exception as e:
                print(f"[ASSETS] Erro ao copiar {filename}: {e}")

prepare_assets()

# Dados dos Serviços da 1/3 Serralheria
SERVICOS = [
    {
        "id": "portoes",
        "titulo": "Portões em Ferro & Madeira",
        "descricao": "Portões sociais e automáticos com esquadrias reforçadas em aço e fechamentos em madeira ou chapa.",
        "icone": "fa-door-closed"
    },
    {
        "id": "estruturas",
        "titulo": "Estruturas Metálicas & Estufas",
        "descricao": "Projetos completos de coberturas, galpões, estufas de vidro e estruturas em aço sob medida.",
        "icone": "fa-cubes"
    },
    {
        "id": "moveis",
        "titulo": "Móveis Industriais Sob Medida",
        "descricao": "Mesas de centro, prateleiras e estruturas decorativas em ferro maciço com tampo de madeira.",
        "icone": "fa-couch"
    },
    {
        "id": "grades",
        "titulo": "Esquadrias & Janelas Trabalhadas",
        "descricao": "Janelas, caixilhos e grades artesanais em ferro com integração para vidros texturizados ou vitrais.",
        "icone": "fa-window-maximize"
    },
    {
        "id": "suportes",
        "titulo": "Peças & Suportes Modulares",
        "descricao": "Fabricação de caixas metálicas, suportes para plantas, base para equipamentos e soldas técnicas.",
        "icone": "fa-screwdriver-wrench"
    },
    {
        "id": "corrimaos",
        "titulo": "Corrimãos & Guarda-Corpos",
        "descricao": "Proteções e corrimãos em aço carbono com tratamento anticorrosivo para área interna e externa.",
        "icone": "fa-stairs"
    }
]

# Projetos REAIS da Galeria da 1/3 Serralheria
PROJETOS = [
    {
        "id": 1,
        "titulo": "Portão Principal em Madeira e Estrutura de Ferro",
        "categoria": "portoes",
        "imagem": "trabalho_portao.jpg",
        "descricao": "Portão social e basculante com requadro em perfil de aço preto e réguas de madeira nobre."
    },
    {
        "id": 2,
        "titulo": "Mesa de Centro Estilo Industrial",
        "categoria": "moveis",
        "imagem": "trabalho_mesa.jpg",
        "descricao": "Estrutura em tubo quadrado de ferro com pintura eletrostática preta e tampo em madeira maciça."
    },
    {
        "id": 3,
        "titulo": "Estufa em Estrutura Metálica e Vidro",
        "categoria": "estruturas",
        "imagem": "trabalho_estufa.jpg",
        "descricao": "Edificação em estrutura de aço carbono preta com fechamento em vidro para jardim."
    },
    {
        "id": 4,
        "titulo": "Janela Trabalhada em Ferro com Vitral",
        "categoria": "grades",
        "imagem": "trabalho_janela.jpg",
        "descricao": "Esquadria em ferro sob medida com divisão geométrica e vidros fantasia coloridos."
    },
    {
        "id": 5,
        "titulo": "Suportes e Caixas Estruturais em Ferro",
        "categoria": "estruturas",
        "imagem": "trabalho_suportes.jpg",
        "descricao": "Estruturas quadradas soldadas em ferro para jardinagem e projetos modulares."
    }
]

@app.route('/')
def index():
    info_empresa = {
        "nome": "1/3 Serralheria",
        "cidade": "Arraial d'Ajuda - BA",
        "telefone": "(73) 988124124",
        "whatsapp": "5573988124124",
        "endereco": "Arraial d'Ajuda, Porto Seguro - BA",
        "horario": "Seg. a Sex.: 07:30 - 18:00 | Sáb.: 07:30 - 13:00"
    }
    return render_template('index.html', empresa=info_empresa, servicos=SERVICOS, projetos=PROJETOS)

@app.route('/api/orcamento', methods=['POST'])
def solicitar_orcamento():
    dados = request.get_json() or request.form
    nome = dados.get('nome', '')
    telefone = dados.get('telefone', '')
    servico = dados.get('servico', 'Geral')
    mensagem = dados.get('mensagem', '')
    
    texto_whatsapp = (
        f"*NOVO PEDIDO DE ORÇAMENTO - SITE*\n\n"
        f"👤 *Nome:* {nome}\n"
        f"📞 *Telefone:* {telefone}\n"
        f"⚒️ *Serviço:* {servico}\n"
        f"📝 *Detalhes:* {mensagem}\n\n"
        f"Localização: Arraial d'Ajuda - BA"
    )
    
    whatsapp_link = f"https://wa.me/5573988124124?text={texto_whatsapp.replace(' ', '%20').replace('\n', '%0A')}"
    
    return jsonify({
        "status": "sucesso",
        "mensagem": "Orçamento solicitado com sucesso!",
        "whatsapp_url": whatsapp_link
    })

if __name__ == '__main__':
    print("🔥 1/3 Serralheria App rodando com fotos reais em http://127.0.0.1:5000")
    app.run(host='0.0.0.0', port=5000, debug=True)
