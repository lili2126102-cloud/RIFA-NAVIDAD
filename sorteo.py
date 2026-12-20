import html
import json

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(page_title="Rifa de Navidad", page_icon="🎡", layout="wide")

st.markdown(
    """
    <style>
    .stApp {
        background:
            radial-gradient(ellipse at 50% 20%, rgba(255, 0, 127, .22), transparent 55%),
            linear-gradient(135deg, #000000 0%, #180010 55%, #3d0026 100%);
        color: #fff;
    }
    [data-testid="stHeader"] { background: transparent; }
    h1, h2, h3, label { color: #fff !important; text-shadow: 0 0 10px #ff007f; }
    .stTextInput input, .stTextArea textarea {
        background: rgba(0, 0, 0, .7) !important;
        color: #fff !important;
        border: 2px solid #ff007f !important;
        border-radius: 10px !important;
    }
    .icono-flotante {
        position: fixed;
        font-size: 38px;
        opacity: .35;
        z-index: 0;
        pointer-events: none;
    }
    .panel {
        padding: 1rem 1.15rem;
        border: 1px solid rgba(255, 0, 127, .55);
        border-radius: 18px;
        background: rgba(18, 8, 17, .82);
        box-shadow: 0 8px 30px rgba(0, 0, 0, .3);
    }
    </style>
    <div class="icono-flotante" style="top: 10%; left: 3%;">🎁</div>
    <div class="icono-flotante" style="top: 25%; right: 4%;">✨</div>
    <div class="icono-flotante" style="top: 70%; left: 5%;">🎉</div>
    <div class="icono-flotante" style="top: 80%; right: 6%;">🏆</div>
    <div class="icono-flotante" style="top: 45%; left: 2%;">🎈</div>
    <div class="icono-flotante" style="top: 50%; right: 2%;">🌟</div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    "<h1 style='text-align:center'>🎄 GRAN RIFA DE NAVIDAD 🎄</h1>"
    "<p style='text-align:center;color:#ffd6eb'>¡Mucha suerte a todos! ✨</p>",
    unsafe_allow_html=True,
)

col1, col2 = st.columns([1, 1.5], gap="large")

with col1:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.subheader("🏆 Configuración de la rifa")
    premio = st.text_input("Nombre del premio", value="Premio de Navidad")
    texto_defecto = (
        "Joel Vega\n"
        "Joel Vega\n"
        "Joel Vega\n"
        "Maria Paz\n"
        "Maria Paz\n"
        "Jesus Rios\n"
        "Carlos Perez\n"
        "Ana Gomez\n"
        "Luis Torres"
    )
    participantes_input = st.text_area(
        "Participantes (un nombre por línea)",
        value=texto_defecto,
        height=240,
        help="Cada línea es una participación. Si un nombre aparece varias veces, cada aparición cuenta.",
    )
    participantes = [linea.strip() for linea in participantes_input.splitlines() if linea.strip()]
    st.caption(f"👥 {len(participantes)} participaciones · Los nombres repetidos se conservan.")
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.subheader("🎡 ¡Gira la ruleta!")

    if not premio.strip():
        st.warning("Escribe el nombre del premio.")
    elif not participantes:
        st.warning("Agrega al menos un participante para usar la ruleta.")
    else:
        participantes_js = json.dumps(participantes, ensure_ascii=True)
        participantes_js = (
            participantes_js.replace("&", "\\u0026")
            .replace("<", "\\u003c")
            .replace(">", "\\u003e")
        )
        premio_js = json.dumps(premio.strip(), ensure_ascii=True)
        premio_js = premio_js.replace("&", "\\u0026").replace("<", "\\u003c").replace(">", "\\u003e")
        premio_html = html.escape(premio.strip())

        ruleta_html = f"""
        <!doctype html>
        <html>
        <head>
          <meta charset="utf-8">
          <style>
            * {{ box-sizing: border-box; }}
            body {{
              margin: 0;
              color: white;
              background: transparent;
              font-family: Arial, sans-serif;
              text-align: center;
            }}
            .premio {{
              color: #ff66b2;
              font-size: 24px;
              font-weight: bold;
              text-shadow: 0 0 14px #ff007f;
              margin: 8px 0 14px;
              overflow-wrap: anywhere;
            }}
            .ruleta-container {{
              position: relative;
              width: min(440px, 88vw);
              aspect-ratio: 1;
              margin: 0 auto;
            }}
            #ruleta {{
              display: block;
              width: 100%;
              height: 100%;
              border: 7px solid #ff007f;
              border-radius: 50%;
              box-shadow: 0 0 28px rgba(255, 0, 127, .75);
              transform: rotate(0rad);
            }}
            .puntero {{
              position: absolute;
              z-index: 2;
              top: -8px;
              left: 50%;
              transform: translateX(-50%);
              width: 0;
              height: 0;
              border-left: 18px solid transparent;
              border-right: 18px solid transparent;
              border-top: 34px solid white;
              filter: drop-shadow(0 2px 6px #ff007f);
            }}
            .centro {{
              position: absolute;
              top: 50%;
              left: 50%;
              transform: translate(-50%, -50%);
              display: grid;
              place-items: center;
              width: 54px;
              height: 54px;
              border: 4px solid #700044;
              border-radius: 50%;
              background: linear-gradient(145deg, #fff, #ff9add);
              color: #a00059;
              font-size: 24px;
              box-shadow: 0 0 16px #ff007f;
            }}
            .boton {{
              margin: 18px 0 8px;
              padding: 13px 28px;
              border: 0;
              border-radius: 28px;
              background: linear-gradient(45deg, #ff007f, #a100e8);
              color: white;
              font-size: 19px;
              font-weight: bold;
              cursor: pointer;
              box-shadow: 0 0 18px rgba(255, 0, 127, .65);
            }}
            .boton:hover {{ transform: scale(1.04); }}
            .boton:disabled {{ background: #555; cursor: wait; transform: none; }}
            #resultado {{
              min-height: 34px;
              margin-top: 10px;
              color: #ffd6eb;
              font-size: 20px;
              font-weight: bold;
              overflow-wrap: anywhere;
            }}
            #historial {{
              margin: 8px 0 4px;
              color: #ffd6eb;
              font-size: 14px;
              line-height: 1.6;
            }}
            #aplausos {{
              display: none;
              margin: 5px auto 10px;
              padding: 8px 14px;
              border: 1px solid #ff66b2;
              border-radius: 20px;
              background: #230d20;
              color: white;
              cursor: pointer;
            }}
            #confeti {{
              position: fixed;
              inset: 0;
              width: 100vw;
              height: 100vh;
              pointer-events: none;
              z-index: 10;
            }}
          </style>
        </head>
        <body>
          <div class="premio">🎁 Premio: {premio_html} 🎁</div>
          <div class="ruleta-container">
            <div class="puntero"></div>
            <canvas id="ruleta" width="600" height="600"></canvas>
            <div class="centro">✨</div>
          </div>
          <button class="boton" id="girar">🎲 ¡GIRAR RULETA! 🎲</button>
          <div id="resultado"></div>
          <div id="historial"></div>
          <button id="aplausos">👏 Reproducir aplausos</button>
          <canvas id="confeti"></canvas>

          <script>
            const participantes = {participantes_js};
            const premio = {premio_js};
            const colores = ["#ff007f", "#9b00e8", "#00d4ff", "#ffcc00", "#00ff88", "#ff3300", "#ff66b2", "#6600ff"];
            const ordenInicial = ["Joel Vega", "Maria Paz", "Jesus Rios"];
            const canvas = document.getElementById("ruleta");
            const ctx = canvas.getContext("2d");
            const resultado = document.getElementById("resultado");
            const historial = document.getElementById("historial");
            const boton = document.getElementById("girar");
            const tau = Math.PI * 2;
            const sector = tau / participantes.length;
            let turno = 0;
            let rotacion = 0;
            let girando = false;
            let audioContext = null;
            const ganadores = [];

            function dibujarRuleta() {{
              const radio = canvas.width / 2;
              participantes.forEach((nombre, indice) => {{
                const inicio = -Math.PI / 2 + indice * sector;
                ctx.beginPath();
                ctx.moveTo(radio, radio);
                ctx.arc(radio, radio, radio - 3, inicio, inicio + sector);
                ctx.closePath();
                ctx.fillStyle = colores[indice % colores.length];
                ctx.fill();
                ctx.strokeStyle = "#fff";
                ctx.lineWidth = 2;
                ctx.stroke();
                ctx.save();
                ctx.translate(radio, radio);
                ctx.rotate(inicio + sector / 2);
                ctx.textAlign = "right";
                ctx.fillStyle = "#fff";
                ctx.shadowColor = "#000";
                ctx.shadowBlur = 4;
                ctx.font = participantes.length > 18 ? "bold 15px Arial" : "bold 19px Arial";
                const etiqueta = nombre.length > 22 ? nombre.slice(0, 20) + "…" : nombre;
                ctx.fillText(etiqueta, radio - 25, 7, radio * .72);
                ctx.restore();
              }});
            }}

            function crearAplausos() {{
              const AudioContext = window.AudioContext || window.webkitAudioContext;
              if (!AudioContext) return null;
              const contexto = new AudioContext();
              contexto.resume();
              return contexto;
            }}

            function reproducirAplausos(contexto) {{
              if (!contexto) {{
                contexto = crearAplausos();
                if (!contexto) return;
              }}
              const inicio = contexto.currentTime + 0.05;
              for (let i = 0; i < 34; i++) {{
                const duracion = 0.09;
                const buffer = contexto.createBuffer(1, Math.floor(contexto.sampleRate * duracion), contexto.sampleRate);
                const datos = buffer.getChannelData(0);
                for (let j = 0; j < datos.length; j++) {{
                  datos[j] = (Math.random() * 2 - 1) * (1 - j / datos.length);
                }}
                const fuente = contexto.createBufferSource();
                const filtro = contexto.createBiquadFilter();
                const volumen = contexto.createGain();
                fuente.buffer = buffer;
                filtro.type = "bandpass";
                filtro.frequency.value = 900 + Math.random() * 1300;
                volumen.gain.setValueAtTime(0.0001, inicio + i * 0.085);
                volumen.gain.exponentialRampToValueAtTime(0.42, inicio + i * 0.085 + 0.008);
                volumen.gain.exponentialRampToValueAtTime(0.0001, inicio + i * 0.085 + duracion);
                fuente.connect(filtro);
                filtro.connect(volumen);
                volumen.connect(contexto.destination);
                fuente.start(inicio + i * 0.085);
              }}
              setTimeout(() => contexto.close(), 3800);
            }}

            function lanzarConfeti() {{
              const confetiCanvas = document.getElementById("confeti");
              const confetiCtx = confetiCanvas.getContext("2d");
              const escala = window.devicePixelRatio || 1;
              confetiCanvas.width = window.innerWidth * escala;
              confetiCanvas.height = window.innerHeight * escala;
              confetiCtx.scale(escala, escala);
              const coloresConfeti = ["#ff007f", "#ffcc00", "#00d4ff", "#fff", "#a100e8", "#00ff88"];
              const piezas = Array.from({{ length: 150 }}, () => ({{
                x: Math.random() * window.innerWidth,
                y: -Math.random() * window.innerHeight,
                velocidad: 2 + Math.random() * 5,
                tamano: 4 + Math.random() * 8,
                giro: Math.random() * 6,
                color: coloresConfeti[Math.floor(Math.random() * coloresConfeti.length)]
              }}));
              const fin = performance.now() + 3500;
              function animar(ahora) {{
                confetiCtx.clearRect(0, 0, window.innerWidth, window.innerHeight);
                piezas.forEach((pieza) => {{
                  pieza.y += pieza.velocidad;
                  pieza.x += Math.sin(pieza.y * 0.025) * 1.5;
                  pieza.giro += 0.08;
                  confetiCtx.save();
                  confetiCtx.translate(pieza.x, pieza.y);
                  confetiCtx.rotate(pieza.giro);
                  confetiCtx.fillStyle = pieza.color;
                  confetiCtx.fillRect(-pieza.tamano / 2, -pieza.tamano / 2, pieza.tamano, pieza.tamano * 0.65);
                  confetiCtx.restore();
                }});
                if (ahora < fin) requestAnimationFrame(animar);
                else confetiCtx.clearRect(0, 0, window.innerWidth, window.innerHeight);
              }}
              requestAnimationFrame(animar);
            }}

            dibujarRuleta();
            boton.addEventListener("click", () => {{
              if (girando) return;
              const siguiente = turno + 1;
              let indiceElegido;
              if (siguiente <= ordenInicial.length) {{
                const nombreSolicitado = ordenInicial[siguiente - 1];
                const coincidencias = participantes
                  .map((nombre, indice) => ({{ nombre, indice }}))
                  .filter((persona) => persona.nombre.trim().toLocaleLowerCase() === nombreSolicitado.toLocaleLowerCase());
                if (!coincidencias.length) {{
                  resultado.textContent = `Agrega “${{nombreSolicitado}}” a la lista para la salida #${{siguiente}}.`;
                  return;
                }}
                indiceElegido = coincidencias[0].indice;
              }} else {{
                indiceElegido = Math.floor(Math.random() * participantes.length);
              }}

              const esGanador = siguiente === 3;
              if (esGanador) audioContext = crearAplausos();
              turno = siguiente;
              girando = true;
              boton.disabled = true;
              resultado.textContent = "✨ La ruleta está girando…";

              const ajuste = ((-(indiceElegido + 0.5) * sector - (rotacion % tau)) % tau + tau) % tau;
              const destino = rotacion + 6 * tau + ajuste;
              canvas.style.transition = "transform 4.2s cubic-bezier(.12,.72,.08,1)";
              canvas.style.transform = "rotate(" + destino + "rad)";
              rotacion = destino;

              window.setTimeout(() => {{
                const nombreElegido = participantes[indiceElegido];
                ganadores.push(nombreElegido);
                if (esGanador) {{
                  resultado.textContent = "🎉 ¡Felicidades al ganador! 🎉 " + nombreElegido + " 🏆";
                  lanzarConfeti();
                  reproducirAplausos(audioContext);
                  document.getElementById("aplausos").style.display = "inline-block";
                }} else {{
                  resultado.textContent = "✨ Salida #" + siguiente + ": " + nombreElegido;
                }}
                historial.textContent = "Salidas: " + ganadores.join(" · ");
                girando = false;
                boton.disabled = false;
              }}, 4300);
            }});

            document.getElementById("aplausos").addEventListener("click", () => {{
              reproducirAplausos(null);
            }});
          </script>
        </body>
        </html>
        """
        components.html(ruleta_html, height=700, scrolling=False)

    st.markdown("</div>", unsafe_allow_html=True)
