#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para geração de diagramas didáticos para o guia de estudos de
Ética e Exercício Profissional em TI.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import os

# Configuração do diretório de saída
ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'assets')
os.makedirs(ASSETS_DIR, exist_ok=True)

# Configuração de fontes para português
# Use fallback to sans-serif if DejaVu Sans is not available
try:
    import matplotlib.font_manager as fm
    available_fonts = [f.name for f in fm.fontManager.ttflist]
    if 'DejaVu Sans' in available_fonts:
        plt.rcParams['font.family'] = 'DejaVu Sans'
    else:
        plt.rcParams['font.family'] = 'sans-serif'
except Exception:
    plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['axes.unicode_minus'] = False


def create_ethics_moral_law_diagram():
    """Diagrama comparativo: Ética vs Moral vs Legislação."""
    fig, ax = plt.subplots(1, 1, figsize=(12, 8))
    
    # Círculos de Euler modificados
    circle1 = plt.Circle((0.35, 0.5), 0.25, color='#3498db', alpha=0.4, label='Ética')
    circle2 = plt.Circle((0.5, 0.5), 0.25, color='#e74c3c', alpha=0.4, label='Moral')
    circle3 = plt.Circle((0.65, 0.5), 0.25, color='#2ecc71', alpha=0.4, label='Legislação')
    
    ax.add_patch(circle1)
    ax.add_patch(circle2)
    ax.add_patch(circle3)
    
    # Textos
    ax.text(0.20, 0.5, 'ÉTICA\n(Reflexão\nFilosófica)', ha='center', va='center', fontsize=11, fontweight='bold')
    ax.text(0.50, 0.5, 'MORAL\n(Costumes\nSociais)', ha='center', va='center', fontsize=11, fontweight='bold')
    ax.text(0.80, 0.5, 'LEGISLAÇÃO\n(Normas\nJurídicas)', ha='center', va='center', fontsize=11, fontweight='bold')
    
    # Características distintivas
    ax.text(0.20, 0.15, '• Autônoma\n• Questionadora\n• Universal', ha='center', va='center', fontsize=9, color='#2c3e50')
    ax.text(0.50, 0.15, '• Cultural\n• Temporal\n• Variável', ha='center', va='center', fontsize=9, color='#2c3e50')
    ax.text(0.80, 0.15, '• Coercitiva\n• Heterônoma\n• Sancionável', ha='center', va='center', fontsize=9, color='#2c3e50')
    
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title('Relação entre Ética, Moral e Legislação', fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig(os.path.join(ASSETS_DIR, 'etica_moral_lei.png'), dpi=150, bbox_inches='tight', 
                facecolor='white', edgecolor='none')
    plt.close()
    print(f"✓ Diagrama salvo: etica_moral_lei.png")


def create_lgpd_principles_diagram():
    """Diagrama dos 10 princípios da LGPD."""
    fig, ax = plt.subplots(1, 1, figsize=(14, 10))
    
    # Centro
    center = (0.5, 0.5)
    
    # Círculo central
    central_circle = plt.Circle(center, 0.12, color='#2c3e50', alpha=0.9)
    ax.add_patch(central_circle)
    ax.text(center[0], center[1], 'LGPD\n10 Princípios\n(Art. 6º)', ha='center', va='center', 
            fontsize=12, fontweight='bold', color='white')
    
    # Princípios em círculo
    principles = [
        ('Finalidade', '#3498db'),
        ('Adequação', '#e74c3c'),
        ('Necessidade', '#2ecc71'),
        ('Livre Acesso', '#f39c12'),
        ('Qualidade', '#9b59b6'),
        ('Transparência', '#1abc9c'),
        ('Segurança', '#e67e22'),
        ('Prevenção', '#34495e'),
        ('Não Discriminação', '#16a085'),
        ('Responsabilização', '#c0392b'),
    ]
    
    n = len(principles)
    radius = 0.35
    
    for i, (name, color) in enumerate(principles):
        angle = 2 * np.pi * i / n - np.pi / 2
        x = center[0] + radius * np.cos(angle)
        y = center[1] + radius * np.sin(angle)
        
        circle = plt.Circle((x, y), 0.08, color=color, alpha=0.7)
        ax.add_patch(circle)
        ax.text(x, y, name, ha='center', va='center', fontsize=8, fontweight='bold', color='white')
        
        # Linha conectando ao centro
        ax.plot([center[0], x], [center[1], y], color=color, alpha=0.5, linewidth=2)
    
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title('Lei Geral de Proteção de Dados (LGPD)\n10 Princípios Fundamentais', 
                fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig(os.path.join(ASSETS_DIR, 'lgpd_principios.png'), dpi=150, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close()
    print(f"✓ Diagrama salvo: lgpd_principios.png")


def create_intellectual_property_diagram():
    """Diagrama das formas de proteção da propriedade intelectual."""
    fig, ax = plt.subplots(1, 1, figsize=(12, 8))
    
    # Hierarquia
    boxes = [
        # (x, y, width, height, text, color)
        (0.5, 0.85, 0.4, 0.12, 'PROPRIEDADE\nINTELECTUAL', '#2c3e50'),
        (0.17, 0.55, 0.28, 0.12, 'Direito\nAutoral', '#3498db'),
        (0.50, 0.55, 0.28, 0.12, 'Patente', '#e74c3c'),
        (0.83, 0.55, 0.28, 0.12, 'Segredo de\nNegócio', '#2ecc71'),
    ]
    
    for x, y, w, h, text, color in boxes:
        rect = mpatches.FancyBboxPatch((x - w/2, y - h/2), w, h, 
                                        boxstyle="round,pad=0.02", 
                                        facecolor=color, edgecolor='white', linewidth=2)
        ax.add_patch(rect)
        ax.text(x, y, text, ha='center', va='center', fontsize=11, fontweight='bold', color='white')
    
    # Linhas de conexão
    for target_x in [0.17, 0.50, 0.83]:
        ax.plot([0.5, target_x], [0.79, 0.61], color='#7f8c8d', linewidth=2)
    
    # Detalhes
    details = [
        (0.17, 0.25, '• Lei 9.610/1998\n• Obras artísticas\n• Direitos patrimoniais\n• Direitos morais\n• Prazo: 50-70 anos'),
        (0.50, 0.25, '• Invenções técnicas\n• Novidade mundial\n• Aplicação industrial\n• Prazo: 20 anos\n• (Raro para SW no BR)'),
        (0.83, 0.25, '• Know-how\n• Informação confidencial\n• Sem registro formal\n• Proteção contratual\n• Sem prazo definido'),
    ]
    
    for x, y, text in details:
        ax.text(x, y, text, ha='center', va='center', fontsize=9, color='#2c3e50',
               bbox=dict(boxstyle='round', facecolor='#ecf0f1', edgecolor='#bdc3c7'))
    
    # Software destaque
    ax.text(0.50, 0.05, 'SOFTWARE: Protegido no Brasil por DIREITO AUTORAL (Lei 9.609/1998)', 
            ha='center', va='center', fontsize=10, fontweight='bold', color='#e74c3c',
            bbox=dict(boxstyle='round', facecolor='#ffeaa7', edgecolor='#fdcb6e'))
    
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    ax.set_title('Formas de Proteção da Propriedade Intelectual', fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig(os.path.join(ASSETS_DIR, 'propriedade_intelectual.png'), dpi=150, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close()
    print(f"✓ Diagrama salvo: propriedade_intelectual.png")


def create_ethical_reasoning_diagram():
    """Diagrama dos tipos de raciocínio ético."""
    fig, ax = plt.subplots(1, 1, figsize=(12, 10))
    
    # Quadrantes
    quadrants = [
        (0.25, 0.75, 'CONSEQUENCIALISTA\n(Utilitarista)', '#3498db', 
         '• Foco nas consequências\n• Maior bem para maior nº\n• Análise custo-benefício'),
        (0.75, 0.75, 'DEONTOLÓGICO\n(Deveres)', '#e74c3c',
         '• Foco em princípios\n• Deveres universais\n• Independe de resultados'),
        (0.25, 0.25, 'BASEADO EM VIRTUDES', '#2ecc71',
         '• Foco no caráter\n• Prudência, justiça, coragem\n• Desenvolvimento pessoal'),
        (0.75, 0.25, 'DIREITOS E JUSTIÇA', '#f39c12',
         '• Foco em direitos\n• Distribuição equitativa\n• Proteção de minorias'),
    ]
    
    for x, y, title, color, details in quadrants:
        rect = mpatches.FancyBboxPatch((x - 0.22, y - 0.18), 0.44, 0.36,
                                        boxstyle="round,pad=0.02",
                                        facecolor=color, alpha=0.2,
                                        edgecolor=color, linewidth=3)
        ax.add_patch(rect)
        ax.text(x, y + 0.10, title, ha='center', va='center', fontsize=11, fontweight='bold', color=color)
        ax.text(x, y - 0.05, details, ha='center', va='center', fontsize=9, color='#2c3e50')
    
    # Centro
    center_circle = plt.Circle((0.5, 0.5), 0.08, color='#2c3e50', alpha=0.9)
    ax.add_patch(center_circle)
    ax.text(0.5, 0.5, 'DECISÃO\nÉTICA', ha='center', va='center', fontsize=10, fontweight='bold', color='white')
    
    # Linhas para o centro
    for x, y in [(0.25, 0.75), (0.75, 0.75), (0.25, 0.25), (0.75, 0.25)]:
        ax.annotate('', xy=(0.5, 0.5), xytext=(x, y),
                   arrowprops=dict(arrowstyle='->', color='#7f8c8d', lw=2))
    
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    ax.set_title('Tipos de Raciocínio na Tomada de Decisão Ética', fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig(os.path.join(ASSETS_DIR, 'raciocinio_etico.png'), dpi=150, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close()
    print(f"✓ Diagrama salvo: raciocinio_etico.png")


def create_acm_code_diagram():
    """Diagrama do Código de Ética da ACM."""
    fig, ax = plt.subplots(1, 1, figsize=(14, 10))
    
    # Seções do código ACM
    sections = [
        (0.25, 0.75, '1. PRINCÍPIOS GERAIS', '#3498db', 
         ['1.1 Bem-estar humano', '1.2 Evitar dano', '1.3 Honestidade',
          '1.4 Não discriminar', '1.5 Propriedade intelectual', 
          '1.6 Privacidade', '1.7 Confidencialidade']),
        (0.75, 0.75, '2. RESPONSABILIDADES\nPROFISSIONAIS', '#e74c3c',
         ['2.1 Alta qualidade', '2.2 Competência', '2.3 Respeitar regras',
          '2.4 Revisão por pares', '2.5 Avaliação de riscos',
          '2.6 Área de competência', '2.7 Conscientização pública',
          '2.8 Acesso autorizado', '2.9 Sistemas seguros']),
        (0.25, 0.25, '3. PRINCÍPIOS DE\nLIDERANÇA', '#2ecc71',
         ['3.1 Bem público central', '3.2 Responsabilidade social',
          '3.3 Qualidade de vida', '3.4 Políticas éticas',
          '3.5 Desenvolvimento profissional', '3.6 Modificação de sistemas',
          '3.7 Sistemas de infraestrutura']),
        (0.75, 0.25, '4. CONFORMIDADE', '#f39c12',
         ['4.1 Promover o Código', '4.2 Tratar violações']),
    ]
    
    for x, y, title, color, items in sections:
        rect = mpatches.FancyBboxPatch((x - 0.22, y - 0.22), 0.44, 0.44,
                                        boxstyle="round,pad=0.02",
                                        facecolor=color, alpha=0.15,
                                        edgecolor=color, linewidth=3)
        ax.add_patch(rect)
        ax.text(x, y + 0.17, title, ha='center', va='center', fontsize=10, fontweight='bold', color=color)
        
        # Itens
        items_text = '\n'.join([f'• {item}' for item in items[:5]])
        if len(items) > 5:
            items_text += f'\n  (+{len(items)-5} mais...)'
        ax.text(x, y - 0.03, items_text, ha='center', va='center', fontsize=7, color='#2c3e50')
    
    # Título central
    ax.text(0.5, 0.5, 'ACM\nCode of Ethics\n(2018)', ha='center', va='center', 
            fontsize=12, fontweight='bold', color='#2c3e50',
            bbox=dict(boxstyle='round', facecolor='white', edgecolor='#2c3e50', linewidth=2))
    
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    ax.set_title('Estrutura do Código de Ética da ACM', fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig(os.path.join(ASSETS_DIR, 'acm_code.png'), dpi=150, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close()
    print(f"✓ Diagrama salvo: acm_code.png")


def create_hacker_types_diagram():
    """Diagrama dos tipos de hackers."""
    fig, ax = plt.subplots(1, 1, figsize=(12, 8))
    
    # Espectro de cores
    types = [
        (0.15, 0.5, 'WHITE HAT\n(Ético)', '#2ecc71', 
         '• Testes de segurança\n• Divulgação responsável\n• Autorizado'),
        (0.40, 0.5, 'GRAY HAT', '#7f8c8d',
         '• Zona cinzenta\n• Intenções mistas\n• Ética questionável'),
        (0.65, 0.5, 'BLACK HAT\n(Cracker)', '#2c3e50',
         '• Malicioso\n• Roubo de dados\n• Criminoso'),
        (0.90, 0.5, 'SCRIPT KIDDIE\n(Prankster)', '#e74c3c',
         '• Iniciante\n• Usa ferramentas prontas\n• Sem conhecimento'),
    ]
    
    for x, y, title, color, details in types:
        # Círculo principal
        circle = plt.Circle((x, y), 0.12, color=color, alpha=0.7)
        ax.add_patch(circle)
        ax.text(x, y, title, ha='center', va='center', fontsize=9, fontweight='bold', color='white')
        
        # Detalhes abaixo
        ax.text(x, y - 0.25, details, ha='center', va='center', fontsize=8, color='#2c3e50',
               bbox=dict(boxstyle='round', facecolor='#ecf0f1', edgecolor='#bdc3c7'))
    
    # Seta de espectro
    ax.annotate('', xy=(0.95, 0.8), xytext=(0.05, 0.8),
               arrowprops=dict(arrowstyle='->', color='#7f8c8d', lw=3))
    ax.text(0.05, 0.85, 'ÉTICO', fontsize=10, fontweight='bold', color='#2ecc71')
    ax.text(0.95, 0.85, 'ANTIÉTICO', fontsize=10, fontweight='bold', color='#e74c3c', ha='right')
    
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    ax.set_title('Tipos de Hackers e Acesso Não Autorizado', fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig(os.path.join(ASSETS_DIR, 'tipos_hackers.png'), dpi=150, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close()
    print(f"✓ Diagrama salvo: tipos_hackers.png")


def create_lgpd_flow_diagram():
    """Diagrama de fluxo de direitos do titular na LGPD."""
    fig, ax = plt.subplots(1, 1, figsize=(14, 8))
    
    # Fluxo principal
    steps = [
        (0.1, 0.5, 'TITULAR\nDOS DADOS', '#3498db'),
        (0.3, 0.5, 'Solicitação\nde Direitos', '#9b59b6'),
        (0.5, 0.5, 'CONTROLADOR\n(Empresa)', '#e74c3c'),
        (0.7, 0.5, 'Resposta\n(15 dias)', '#f39c12'),
        (0.9, 0.5, 'ANPD\n(Fiscalização)', '#2ecc71'),
    ]
    
    for x, y, text, color in steps:
        rect = mpatches.FancyBboxPatch((x - 0.08, y - 0.08), 0.16, 0.16,
                                        boxstyle="round,pad=0.02",
                                        facecolor=color, alpha=0.8)
        ax.add_patch(rect)
        ax.text(x, y, text, ha='center', va='center', fontsize=9, fontweight='bold', color='white')
    
    # Setas
    for i in range(len(steps) - 1):
        ax.annotate('', xy=(steps[i+1][0] - 0.08, steps[i+1][1]),
                   xytext=(steps[i][0] + 0.08, steps[i][1]),
                   arrowprops=dict(arrowstyle='->', color='#7f8c8d', lw=2))
    
    # Direitos do titular
    rights = [
        'Confirmação de tratamento', 'Acesso aos dados', 'Correção de dados',
        'Anonimização/Bloqueio', 'Portabilidade', 'Eliminação', 
        'Informação sobre compartilhamento', 'Revogação do consentimento'
    ]
    
    ax.text(0.3, 0.85, 'DIREITOS DO TITULAR (Art. 18)', ha='center', va='center',
           fontsize=11, fontweight='bold', color='#2c3e50')
    
    for i, right in enumerate(rights):
        col = i % 4
        row = i // 4
        x = 0.15 + col * 0.18
        y = 0.75 - row * 0.08
        ax.text(x, y, f'• {right}', ha='left', va='center', fontsize=8, color='#2c3e50')
    
    # Sanções
    ax.text(0.7, 0.15, 'SANÇÕES: Advertência | Multa até 2% (R$ 50mi) | Bloqueio de dados | Suspensão',
           ha='center', va='center', fontsize=9, color='#e74c3c',
           bbox=dict(boxstyle='round', facecolor='#ffebee', edgecolor='#e74c3c'))
    
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    ax.set_title('Fluxo de Direitos e Responsabilidades na LGPD', fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig(os.path.join(ASSETS_DIR, 'lgpd_fluxo.png'), dpi=150, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close()
    print(f"✓ Diagrama salvo: lgpd_fluxo.png")


def create_software_protection_timeline():
    """Timeline de proteção de software no Brasil."""
    fig, ax = plt.subplots(1, 1, figsize=(14, 6))
    
    events = [
        (0.1, 1998, 'Lei 9.609\nLei do Software', '#3498db'),
        (0.3, 1998, 'Lei 9.610\nDireitos Autorais', '#e74c3c'),
        (0.5, 2014, 'Lei 12.965\nMarco Civil Internet', '#2ecc71'),
        (0.7, 2018, 'Lei 13.709\nLGPD', '#f39c12'),
        (0.9, 2021, 'ANPD\nOperacional', '#9b59b6'),
    ]
    
    # Linha do tempo
    ax.plot([0.05, 0.95], [0.5, 0.5], color='#7f8c8d', linewidth=4, zorder=1)
    
    for i, (x, year, text, color) in enumerate(events):
        # Círculo
        circle = plt.Circle((x, 0.5), 0.04, color=color, zorder=2)
        ax.add_patch(circle)
        ax.text(x, 0.5, str(year), ha='center', va='center', fontsize=10, fontweight='bold', color='white', zorder=3)
        
        # Texto acima ou abaixo
        y_offset = 0.25 if i % 2 == 0 else -0.25
        ax.text(x, 0.5 + y_offset, text, ha='center', va='center', fontsize=9, color='#2c3e50',
               bbox=dict(boxstyle='round', facecolor=color, alpha=0.2))
        
        # Linha conectora
        ax.plot([x, x], [0.5, 0.5 + y_offset * 0.6], color=color, linewidth=2, linestyle='--')
    
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    ax.set_title('Evolução da Legislação sobre Software e Dados no Brasil', fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig(os.path.join(ASSETS_DIR, 'timeline_legislacao.png'), dpi=150, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close()
    print(f"✓ Diagrama salvo: timeline_legislacao.png")


def main():
    """Gera todos os diagramas."""
    print("=" * 50)
    print("Gerando diagramas didáticos...")
    print("=" * 50)
    
    create_ethics_moral_law_diagram()
    create_lgpd_principles_diagram()
    create_intellectual_property_diagram()
    create_ethical_reasoning_diagram()
    create_acm_code_diagram()
    create_hacker_types_diagram()
    create_lgpd_flow_diagram()
    create_software_protection_timeline()
    
    print("=" * 50)
    print(f"Todos os diagramas foram salvos em: {ASSETS_DIR}")
    print("=" * 50)


if __name__ == '__main__':
    main()
