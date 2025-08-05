import asyncio
from fastapi import WebSocket
from backend.speech_to_text import transcribe_audio
from backend.text_to_speech import speak_text
from backend.llm_chat import ask_llm, ask_llm_stream_async
from starlette.websockets import WebSocketState

async def handle_audio_ws(websocket: WebSocket):
    await websocket.accept()
    audio_buffer = bytearray()

    try:
        while True:
            data = await websocket.receive_bytes()
            audio_buffer.extend(data)

            # if len(audio_buffer) > 16000 * 2 * 3:  # 3 seconds of 16kHz 16-bit audio
            #     transcript = transcribe_audio(audio_buffer)
            #     response = ask_llm(transcript)
            #     audio_reply = speak_text(response)
            #     print("Audio reply size:", len(audio_reply))
                
            #     # Send metadata about the audio chunk
            #     await websocket.send_json({
            #         "type": "response",
            #         "text": response,
            #         "audio_format": "mp3"  # optional
            #     })
            #     await websocket.send_bytes(audio_reply)

            if len(audio_buffer) > 16000 * 2 * 3:
                transcript = transcribe_audio(audio_buffer)
                print("Transcript:", transcript)
                if not transcript.strip():
                    await websocket.send_json({"type": "error", "message": "No speech detected."})
                    audio_buffer.clear()
                    return
                
                await websocket.send_json({
                    "type": "transcript",
                    "text": transcript
                })

                # Stream LLM response
                reply_text = ""
                async for chunk in ask_llm_stream_async(transcript):
                    reply_text += chunk
                    await websocket.send_json({
                        "type": "partial_text",
                        "text": reply_text
                    })
                print("Reply text:", reply_text)
                if not reply_text.strip():
                    await websocket.send_json({"type": "error", "message": "LLM returned empty response."})
                    audio_buffer.clear()
                    return

                # Optionally: do final audio conversion once full reply is ready
                audio_reply = speak_text(reply_text)
                await websocket.send_json({
                    "type": "audio",
                    "audio_format": "mp3"
                })
                await websocket.send_bytes(audio_reply)


                audio_buffer.clear()
    except Exception as e:
        print(f"WebSocket error: {e}")
    finally:
        if websocket.client_state != WebSocketState.DISCONNECTED:
            await websocket.close()


