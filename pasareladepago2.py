import os
import telebot
from telebot import types
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
import os

class CambiarParaRender(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(b"El Puente Estoico - Sistema Operativo")

def iniciar_servidor_falso():
    puerto = int(os.environ.get("PORT", 8000))
    servidor = HTTPServer(("0.0.0.0", puerto), CambiarParaRender)
    servidor.serve_forever()

threading.Thread(target=iniciar_servidor_falso, daemon=True).start()
# =====================================================================
# 1. CONFIGURACIÓN GENERAL
# =====================================================================
TOKEN_TELEGRAM = "8804775668:AAEvTHFlYcaQ6Vl9KwTF_Q-7t-wL4IdYc7Y"

MI_CHAT_ID_PERSONAL = 8397609710  
MI_BINANCE_ID = "1249603734"
PRECIO_USDT = 4.99

PDF_DEMO = "Muestra_Gratuita_elpuenteestoico.pdf"
PDF_COMPLETO = "Reto21_Dias_elpuenteestoico.pdf"
ARCHIVO_USUARIOS = "usuarios_activos.txt"

bot = telebot.TeleBot(TOKEN_TELEGRAM)

transacciones_pendientes = {}
estado_conversacion = {} 

# =====================================================================
# 2. EL CEREBRO GRABADO (AMPLIADO Y MEJORADO)
# =====================================================================
def obtener_respuesta_pregrabada(texto_usuario):
    texto = texto_usuario.lower()
    
    # 1. Preguntas sobre Pagos, Precio y Métodos
    if any(palabra in texto for palabra in ["precio", "costo", "cuesta", "pagar", "pago", "pagos", "aceptan", "dolares", "usdt", "metodo", "método", "binance"]):
        return (
            f"💰 *SOBRE EL PASE DE ENTRADA*\n\n"
            f"El acceso total a la forja del Reto de 21 Días tiene un valor de *{PRECIO_USDT} USDT*.\n\n"
            "Solo aceptamos pagos a través de **Binance Pay**. ¿Por qué? Porque el estoicismo exige control y libertad. Binance nos permite operar sin fronteras ni bloqueos bancarios tradicionales.\n\n"
            "Si estás listo para dar el paso, presiona el botón **🧠 Comprar Reto 21 Días** en el menú inferior y te daré las instrucciones exactas. @elpuenteestoico"
        )
    
    # 2. Preguntas sobre qué lo hace Diferente / Qué contiene
    elif any(palabra in texto for palabra in ["trata", "especial", "contiene", "sirve", "beneficio", "guia", "guía", "demas", "demás", "diferente", "diferencia"]):
        return (
            "🔥 *LO QUE NOS SEPARA DEL RESTO*\n\n"
            "Allá afuera sobran los libros llenos de filosofía barata y frases motivacionales que olvidas al día siguiente.\n\n"
            "Este manual NO es teoría. Es un sistema táctico de 21 días. Cada capítulo exige una acción. Está diseñado para romper tus malos hábitos, bloquear la gratificación instantánea y forjar una mente que no se quiebre ante el estrés.\n\n"
            "Descarga la Muestra Gratuita en el menú inferior y compruébalo tú mismo. @elpuenteestoico"
        )
        
    # 3. Preguntas sobre Seguridad / Confianza / Estafas
    elif any(palabra in texto for palabra in ["seguro", "confiable", "estafa", "garantia", "garantía", "confiar", "real"]):
        return (
            "🛡️ *SOBRE LA CONFIANZA*\n\n"
            "Un estoico se basa en hechos, no en palabras. Nuestro sistema está automatizado: en el instante en que tu ID de Binance es validado por la administración, el servidor libera tu archivo premium directamente en este chat.\n\n"
            "Tú tienes el control. Puedes descargar la muestra primero, evaluar la calidad del conocimiento y decidir si somos dignos de tu inversión. @elpuenteestoico"
        )
    
    # 4. Preguntas sobre el Tiempo
    elif any(palabra in texto for palabra in ["tiempo", "duracion", "dias", "largo", "horas"]):
        return (
            "⏳ El reto está estructurado en *21 días exactos*. Un capítulo diario. Te tomará menos de 15 minutos al día leerlo y aplicar el ejercicio. Mucho menos tiempo del que pierdes deslizando la pantalla de tu celular sin rumbo. @elpuenteestoico"
        )

    # 5. RESPUESTA POR DEFECTO (Escudo protector)
    else:
        return (
            "Mi propósito aquí es guiarte hacia la forja de tu carácter. El estoicismo nos enseña a enfocarnos solo en lo que podemos controlar.\n\n"
            "👇 *Utiliza los botones de abajo:* Presiona **🎁 Prueba Gratuita** para ver la calidad del material, o elige **🧠 Comprar Reto 21 Días** si estás listo para la transformación. @elpuenteestoico"
        )

# =====================================================================
# 3. MENÚ PRINCIPAL
# =====================================================================
def menu_principal():
    markup = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    markup.add(types.KeyboardButton("🎁 Prueba Gratuita (Muestra)"), types.KeyboardButton("🧠 Comprar Reto 21 Días"))
    return markup

# =====================================================================
# 4. FLUJO DE BIENVENIDA
# =====================================================================
@bot.message_handler(commands=['start'])
def bienvenido(message):
    id_usuario = message.chat.id
    estado_conversacion[id_usuario] = "ESPERANDO_NOMBRE"
    
    texto_saludo = (
        "Saludos. Soy la voz y guía de *@elpuenteestoico*.\n\n"
        "Antes de comenzar a forjar tu mente y explicarte cómo funciona este ecosistema, dime... "
        "¿Cuál es tu nombre, guerrero?"
    )
    bot.send_message(id_usuario, texto_saludo, parse_mode="Markdown")

# =====================================================================
# 5. PROCESAMIENTO CENTRAL DE MENSAJES 
# =====================================================================
@bot.message_handler(func=lambda message: True, content_types=['text'])
def manejar_mensajes(message):
    id_usuario = message.chat.id
    texto_recibido = message.text.strip()

    # --- FASE 1: CAPTURAR EL NOMBRE ---
    if estado_conversacion.get(id_usuario) == "ESPERANDO_NOMBRE":
        nombre = texto_recibido
        estado_conversacion[id_usuario] = "NORMAL"
        
        texto_persuasion = (
            f"Bienvenido a la forja, *{nombre.upper()}*.\n\n"
            "La mayoría de las personas hoy en día viven esclavizadas por sus emociones. "
            "Buscan dopamina barata, huyen de la fricción y se quiebran ante el primer problema.\n\n"
            "Aquí hacemos lo contrario. Este espacio fue creado para destruir tu fragilidad mental.\n\n"
            "El *Reto de 21 Días* es un sistema estructurado para reprogramar tus hábitos "
            "y construir un carácter inquebrantable basado en las enseñanzas de Marco Aurelio y Séneca.\n\n"
            "Abajo tienes el menú. Puedes descargar la **Muestra Gratuita** para ver el inicio del camino, "
            "o adquirir el Reto completo si estás listo para el compromiso real. @elpuenteestoico"
        )
        
        if os.path.exists("portada.png"):
            with open("portada.png", 'rb') as foto:
                bot.send_photo(id_usuario, foto, caption=texto_persuasion, parse_mode="Markdown", reply_markup=menu_principal())
        else:
            bot.send_message(id_usuario, texto_persuasion, parse_mode="Markdown", reply_markup=menu_principal())
        return

    # --- FASE 2: BOTONES DEL MENÚ ---
    if texto_recibido == "🎁 Prueba Gratuita (Muestra)":
        if os.path.exists(PDF_DEMO):
            bot.send_message(id_usuario, "⏳ Abriendo la bóveda de conocimiento...")
            
            # COPYWRITING MEJORADO PARA LA MUESTRA
            texto_muestra = (
                "📜 *EL PERGAMINO ESTÁ EN TUS MANOS.*\n\n"
                "No guardes este archivo para 'leerlo después'. La procrastinación es el enemigo de la disciplina.\n\n"
                "Abre la muestra, devora su contenido y pregúntate si estás dispuesto a destruir tus debilidades.\n\n"
                "*Herejía es leer y no aplicar.* @elpuenteestoico"
            )
            
            with open(PDF_DEMO, 'rb') as pdf:
                bot.send_document(id_usuario, pdf, caption=texto_muestra, parse_mode="Markdown")
        else:
            bot.send_message(id_usuario, "❌ El archivo de muestra no está disponible en este momento.")
        return

    elif texto_recibido == "🧠 Comprar Reto 21 Días":
        texto_gancho = (
            "⚔️ *ESTÁS A PUNTO DE DAR EL PASO DEFINITIVO*\n\n"
            "La muestra gratuita es solo una gota en el océano. El manual premium de 21 días está diseñado para obligarte a tomar acción real. "
            "Invertir en tu mentalidad no es un gasto, es la única ventaja injusta que nadie podrá robarte jamás."
        )
        markup_pago = types.InlineKeyboardMarkup()
        markup_pago.add(types.InlineKeyboardButton("💳 Proceder al Pago (Binance)", callback_data="proceder_pago"))
        bot.send_message(id_usuario, texto_gancho, parse_mode="Markdown", reply_markup=markup_pago)
        return

    # --- FASE 3: RECEPCIÓN DE TXID DE BINANCE ---
    elif id_usuario in transacciones_pendientes and transacciones_pendientes[id_usuario]['estado'] == "ESPERANDO_TXID":
        transacciones_pendientes[id_usuario]['estado'] = "EN_REVISION"
        bot.send_message(id_usuario, "🔄 *Enviando el ID a los registros de la forja... Espera la verificación.*", parse_mode="Markdown")
        
        markup_admin = types.InlineKeyboardMarkup()
        markup_admin.add(
            types.InlineKeyboardButton("✅ Aprobar Pago", callback_data=f"aprobar_{id_usuario}"),
            types.InlineKeyboardButton("❌ Rechazar", callback_data=f"rechazar_{id_usuario}")
        )
        bot.send_message(MI_CHAT_ID_PERSONAL, f"🔔 *NUEVO PAGO A REVISAR*\nID: `{id_usuario}`\nTXID: `{texto_recibido}`", parse_mode="Markdown", reply_markup=markup_admin)
        return

    # --- FASE 4: RESPUESTA PREGRABADA ---
    else:
        bot.send_chat_action(id_usuario, 'typing')
        respuesta_texto = obtener_respuesta_pregrabada(texto_recibido)
        bot.send_message(id_usuario, respuesta_texto, parse_mode="Markdown")

# =====================================================================
# 6. PASARELA BINANCE MEJORADA (PASO A PASO)
# =====================================================================
@bot.callback_query_handler(func=lambda call: call.data == "proceder_pago")
def enviar_pasarela(call):
    id_usuario = call.message.chat.id
    
    # PASARELA DE PAGO CON POR QUÉ Y PASO A PASO VISUAL
    texto_pago = (
        f"👑 *PASARELA DE FORJA ACTIVADA*\n\n"
        f"Operamos exclusivamente con **Binance Pay**. Es un ecosistema global, sin intermediarios bancarios, rápido y bajo tu control total.\n\n"
        f"📌 *INSTRUCCIONES EXACTAS:*\n"
        f"1️⃣ Abre tu app de Binance y entra a *Binance Pay*.\n"
        f"2️⃣ Selecciona enviar por *ID de Binance* (Binance ID).\n"
        f"3️⃣ Ingresa nuestra credencial oficial: `{MI_BINANCE_ID}`\n"
        f"4️⃣ Transfiere el valor exacto de: *{PRECIO_USDT} USDT*\n\n"
        f"⚠️ *PASO FINAL Y OBLIGATORIO:*\n"
        f"Al completar el pago, Binance te dará un **ID de la Orden** (un número largo en tu recibo). Cópialo y pégalo **AQUÍ MISMO COMO RESPUESTA**.\n\n"
        f"Al enviar el número, el sistema validará los fondos y liberará tu arsenal."
    )
    
    transacciones_pendientes[id_usuario] = {'estado': "ESPERANDO_TXID"}
    bot.send_message(id_usuario, texto_pago, parse_mode="Markdown")
    bot.answer_callback_query(call.id)

# =====================================================================
# 7. PANEL DE CONTROL Y FELICITACIÓN ÉPICA
# =====================================================================
@bot.callback_query_handler(func=lambda call: call.data.startswith(("aprobar_", "rechazar_")))
def procesar_decision_admin(call):
    if call.message.chat.id != MI_CHAT_ID_PERSONAL:
        return
    
    accion, id_cliente = call.data.split("_")
    id_cliente = int(id_cliente)
    
    if accion == "aprobar":
        # COPYWRITING DE TRIUNFO (Felicitación al cliente)
        texto_triunfo = (
            "⚡️ *PACTO SELLADO. PAGO VERIFICADO CON ÉXITO.* ⚡️\n\n"
            "Felicidades, guerrero. Hoy acabas de separarte del 99% de las personas que solo consumen dopamina y nunca invierten en su mente.\n\n"
            "Has comprado tu libertad mental. Aquí abajo se entrega tu arsenal, el *Reto de 21 Días* íntegro.\n\n"
            "Desaparece. Estudia. Aplica. Nos vemos en la cima. @elpuenteestoico"
        )
        bot.send_message(id_cliente, texto_triunfo, parse_mode="Markdown")
        
        if os.path.exists(PDF_COMPLETO):
            with open(PDF_COMPLETO, 'rb') as pdf:
                bot.send_document(id_cliente, pdf)
                
        bot.edit_message_text(f"✅ Has APROBADO la venta del cliente {id_cliente}.", MI_CHAT_ID_PERSONAL, call.message.message_id)
        if id_cliente in transacciones_pendientes: del transacciones_pendientes[id_cliente]

    elif accion == "rechazar":
        texto_rechazo = (
            "❌ *ALERTA: TRANSACCIÓN NO VÁLIDA*\n\n"
            "El ID enviado no se refleja en nuestra bóveda de Binance. Asegúrate de haber copiado correctamente el **ID de la Orden** del recibo o verifica que el pago se haya completado.\n\n"
            "Intenta enviar el código numérico nuevamente."
        )
        bot.send_message(id_cliente, texto_rechazo, parse_mode="Markdown")
        bot.edit_message_text(f"❌ Has RECHAZADO la orden del cliente {id_cliente}.", MI_CHAT_ID_PERSONAL, call.message.message_id)
        if id_cliente in transacciones_pendientes: transacciones_pendientes[id_cliente]['estado'] = "ESPERANDO_TXID"
        
    bot.answer_callback_query(call.id)

if __name__ == "__main__":
    print("🚀 Bot @elpuenteestoico (Modo Ventas de Alto Impacto) encendido y listo.")
    bot.infinity_polling()
