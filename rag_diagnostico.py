"""
IA Yadira - Herramienta de Diagnostico RAG
Valida si los PDFs se estan usando correctamente en las respuestas.
Ejecutar: python rag_diagnostico.py
"""

import sys
import json
import time
from pathlib import Path

BASE_DIR = Path(__file__).parent
sys.path.insert(0, str(BASE_DIR))

from src.knowledge_base import KnowledgeBase
from src.pdf_processor import PDFProcessor
from src.ai_engine import AIEngine

VERDE = "\033[92m"
ROJO = "\033[91m"
AMARILLO = "\033[93m"
AZUL = "\033[94m"
RESET = "\033[0m"
NEGRITA = "\033[1m"

def titulo(texto):
    print(f"\n{NEGRITA}{AZUL}{'='*60}{RESET}")
    print(f"{NEGRITA}{AZUL}  {texto}{RESET}")
    print(f"{NEGRITA}{AZUL}{'='*60}{RESET}")

def ok(texto):
    print(f"  {VERDE}[OK]{RESET} {texto}")

def error(texto):
    print(f"  {ROJO}[ERROR]{RESET} {texto}")

def aviso(texto):
    print(f"  {AMARILLO}[AVISO]{RESET} {texto}")

def info(texto):
    print(f"  {AZUL}[INFO]{RESET} {texto}")


# ============================================================
# TEST 1: Estado del indice vectorial
# ============================================================
def test_indice(kb: KnowledgeBase):
    titulo("TEST 1: Estado del Indice Vectorial")

    stats = kb.get_stats()
    total = stats["total_chunks"]
    sources = stats["sources"]

    if total == 0:
        error("No hay documentos indexados. Carga PDFs desde la app primero.")
        return False

    ok(f"Total de chunks indexados: {total}")

    if sources:
        ok(f"Fuentes encontradas: {len(sources)} PDF(s)")
        for src, count in sources.items():
            info(f"  - {src}: {count} chunks")
    else:
        aviso("No se encontraron metadatos de fuentes")

    if kb.tfidf_index:
        ok("Indice TF-IDF activo")
    elif kb.use_transformers and kb.embeddings is not None:
        ok("Indice de embeddings semanticos activo (sentence-transformers)")
    else:
        error("No hay indice activo — la busqueda no funcionara")
        return False

    return True


# ============================================================
# TEST 2: Calidad de recuperacion (retrieval)
# ============================================================
def test_retrieval(kb: KnowledgeBase):
    titulo("TEST 2: Calidad de Recuperacion (Retrieval)")

    if not kb.has_documents():
        aviso("Saltando — no hay documentos cargados")
        return

    # Extraer palabras clave reales de los documentos para probar
    sample_texts = [doc["text"][:100] for doc in kb.documents[:5]]
    print(f"\n  Muestra de contenido indexado:")
    for i, t in enumerate(sample_texts):
        info(f"  Chunk {i+1}: {t[:80]}...")

    # Queries de prueba genericas
    queries_prueba = [
        "modelo de negocios",
        "estrategia empresarial",
        "cliente segmento mercado",
        "ingresos costos valor",
    ]

    print(f"\n  Resultados de busqueda:")
    exitos = 0
    for query in queries_prueba:
        resultados = kb.search(query, top_k=2)
        if resultados:
            ok(f"Query '{query}' -> {len(resultados)} fragmento(s) recuperado(s)")
            for r in resultados:
                lineas = r.split('\n')
                info(f"    {lineas[0]}")  # Muestra fuente y pagina
            exitos += 1
        else:
            aviso(f"Query '{query}' -> Sin resultados")

    if exitos == 0:
        error("Ninguna query retorno resultados. El indice puede estar vacio o corrupto.")
    elif exitos < len(queries_prueba) // 2:
        aviso(f"Solo {exitos}/{len(queries_prueba)} queries retornaron resultados. Cobertura baja.")
    else:
        ok(f"Cobertura de retrieval: {exitos}/{len(queries_prueba)} queries exitosas")


# ============================================================
# TEST 3: Inyeccion de contexto en el prompt
# ============================================================
def test_inyeccion_contexto(kb: KnowledgeBase):
    titulo("TEST 3: Verificacion de Inyeccion de Contexto en Prompt")

    if not kb.has_documents():
        aviso("Saltando — no hay documentos cargados")
        return

    query = "modelo de negocios"
    contexto = ""

    if kb.has_documents():
        relevant = kb.search(query, top_k=3)
        if relevant:
            contexto = "\n\nContexto de documentos cargados:\n" + "\n---\n".join(relevant)

    if contexto:
        ok("Contexto recuperado y listo para inyectar en el prompt")
        info(f"Longitud del contexto: {len(contexto)} caracteres")
        info(f"Preview: {contexto[:200]}...")

        # Verificar que el contexto menciona fuentes
        if "[Fuente:" in contexto:
            ok("El contexto incluye referencias a fuentes (nombre del PDF y pagina)")
        else:
            aviso("El contexto no incluye referencias de fuente — dificil rastrear origen")

        # Advertir si el contexto es muy largo
        if len(contexto) > 1000:
            aviso(f"Contexto largo ({len(contexto)} chars) — puede saturar la ventana de tokens")
            aviso("Considera reducir top_k=3 a top_k=2 o acortar los chunks")
        else:
            ok("Longitud del contexto dentro de limites seguros")
    else:
        error("No se pudo recuperar contexto — el RAG no esta funcionando")


# ============================================================
# TEST 4: Experimento de aislamiento RAG vs Modelo base
# ============================================================
def test_aislamiento_rag(kb: KnowledgeBase, ai: AIEngine):
    titulo("TEST 4: Experimento RAG vs Conocimiento Base del Modelo")

    if not kb.has_documents():
        aviso("Saltando — necesitas cargar PDFs para esta prueba")
        return

    if ai.use_fallback or not ai.model:
        aviso("Saltando — modelo LLM no disponible")
        return

    # Extraer un fragmento real del PDF para crear pregunta de control
    if kb.documents:
        muestra = kb.documents[0]["text"][:200]
        fuente = kb.documents[0]["metadata"].get("source", "documento")
        print(f"\n  Fragmento real del PDF '{fuente}':")
        info(f"  '{muestra[:150]}...'")

        print(f"\n  {NEGRITA}PRUEBA A: Sin contexto PDF (solo modelo base){RESET}")
        t1 = time.time()
        resp_sin_rag = ai.generate(
            "Segun los documentos cargados, cual es el tema principal que se trata?",
            history=[],
            context=""  # Sin contexto
        )
        t_sin = time.time() - t1
        info(f"  Respuesta ({t_sin:.1f}s): {resp_sin_rag[:200]}...")

        print(f"\n  {NEGRITA}PRUEBA B: Con contexto PDF (RAG activo){RESET}")
        relevant = kb.search("tema principal contenido", top_k=2)
        ctx = "\n\nContexto:\n" + "\n---\n".join(relevant) if relevant else ""
        t2 = time.time()
        resp_con_rag = ai.generate(
            "Segun los documentos cargados, cual es el tema principal que se trata?",
            history=[],
            context=ctx  # Con contexto RAG
        )
        t_con = time.time() - t2
        info(f"  Respuesta ({t_con:.1f}s): {resp_con_rag[:200]}...")

        # Comparar respuestas
        print(f"\n  {NEGRITA}Analisis:{RESET}")
        if resp_sin_rag != resp_con_rag:
            ok("Las respuestas DIFIEREN — el RAG esta influyendo en las respuestas")
        else:
            aviso("Las respuestas son identicas — el RAG puede no estar siendo utilizado")

        if any(word in resp_con_rag.lower() for word in muestra.lower().split()[:5]):
            ok("La respuesta CON RAG menciona terminos del PDF — confirmado uso del documento")
        else:
            aviso("La respuesta no refleja claramente el contenido del PDF")


# ============================================================
# TEST 5: Diagnostico de errores comunes
# ============================================================
def test_errores_comunes(kb: KnowledgeBase):
    titulo("TEST 5: Diagnostico de Errores Comunes")

    # Error 1: Vectorstore corrupto
    vs_path = BASE_DIR / "vectorstore" / "index.pkl"
    if vs_path.exists():
        ok(f"Archivo de indice existe ({vs_path.stat().st_size / 1024:.1f} KB)")
        if vs_path.stat().st_size < 1:
            error("Archivo de indice vacio — regenera el indice cargando PDFs")
    else:
        error("No existe index.pkl — nunca se han cargado PDFs o se borro el indice")

    # Error 2: Chunks demasiado grandes
    if kb.documents:
        tamanios = [len(doc["text"].split()) for doc in kb.documents]
        promedio = sum(tamanios) / len(tamanios)
        maximo = max(tamanios)
        info(f"Promedio de palabras por chunk: {promedio:.0f}")
        info(f"Chunk mas grande: {maximo} palabras")

        if maximo > 600:
            aviso("Chunks muy grandes — pueden saturar el contexto del modelo")
            aviso("Recomendacion: chunk_size=400 en pdf_processor.py")
        else:
            ok("Tamano de chunks dentro del rango optimo")

    # Error 3: PDFs sin texto extraible
    pdf_dir = BASE_DIR / "data"
    info("Verifica que tus PDFs tienen texto seleccionable (no imagenes escaneadas)")
    info("Si el PDF es solo imagen, necesitas OCR — herramienta: Adobe Acrobat o tesseract")

    # Error 4: Threshold de similitud muy alto
    if kb.use_transformers:
        aviso("Threshold de similitud: 0.3 — si no retorna resultados, puede ser muy alto")
        info("Solucion: reducir umbral en knowledge_base.py linea: 'if scores[idx] > 0.3'")


# ============================================================
# REPORTE FINAL
# ============================================================
def generar_reporte(kb: KnowledgeBase):
    titulo("REPORTE FINAL — Guia de Validacion Manual")

    stats = kb.get_stats()

    print(f"""
{NEGRITA}PREGUNTAS DE PRUEBA RECOMENDADAS:{RESET}

Para verificar que el RAG usa TUS PDFs, hazle preguntas muy especificas
que SOLO podrian responderse con el contenido de tus documentos:

  1. "Segun [nombre del PDF], cual es la definicion de X?"
  2. "Que dice el documento sobre [termino muy especifico del PDF]?"
  3. "Menciona un dato especifico que aparece en los documentos cargados"
  4. "Segun tus documentos, cuales son los pasos para Y?"

{NEGRITA}SENALES DE QUE EL RAG FUNCIONA:{RESET}
  + La respuesta menciona terminos muy especificos de tus PDFs
  + La respuesta difiere de la respuesta sin PDFs cargados
  + La respuesta cita conceptos que no son conocimiento general
  + Los tiempos de respuesta son ligeramente mayores (busqueda en indice)

{NEGRITA}SENALES DE QUE EL RAG NO FUNCIONA:{RESET}
  - Respuestas identicas con y sin PDFs cargados
  - Respuestas muy genericas que no reflejan tu documento
  - El modelo dice "no tengo informacion sobre eso" ignorando el PDF
  - Contexto vacio en los logs de consola

{NEGRITA}ESTADO ACTUAL DEL SISTEMA:{RESET}
  - Chunks indexados: {stats['total_chunks']}
  - Documentos: {len(stats['sources'])} PDF(s)
  - Metodo de busqueda: {'Embeddings semanticos' if kb.use_transformers else 'TF-IDF lexica'}

{NEGRITA}BUENAS PRACTICAS PARA MEJORES RESULTADOS:{RESET}
  1. Usa PDFs con texto seleccionable (no escaneados)
  2. Carga PDFs directamente relacionados al tema de tu consulta
  3. Haz preguntas que usen palabras clave del documento
  4. Limpia el indice y recarga si cambias los PDFs (boton limpiar)
  5. Chunk size optimo: 300-500 palabras por fragmento
""")


# ============================================================
# MAIN
# ============================================================
def main():
    print(f"\n{NEGRITA}IA Yadira — Herramienta de Diagnostico RAG{RESET}")
    print("Validando uso efectivo de documentos PDF en las respuestas\n")

    # Inicializar componentes
    kb = KnowledgeBase()
    pdf_proc = PDFProcessor()
    ai = AIEngine()

    print("Iniciando modelo de IA (puede tardar 30-60 segundos)...")
    ai.initialize()

    # Ejecutar tests
    indice_ok = test_indice(kb)
    test_retrieval(kb)
    test_inyeccion_contexto(kb)

    if indice_ok:
        test_aislamiento_rag(kb, ai)

    test_errores_comunes(kb)
    generar_reporte(kb)

    print(f"\n{VERDE}{NEGRITA}Diagnostico completado.{RESET}")
    print("Si necesitas ayuda interpretando los resultados, comparte la salida completa.\n")


if __name__ == "__main__":
    main()
