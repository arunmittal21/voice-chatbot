import logging
import sys

# from app.core.async_context import request_id_var


# class RequestIdFilter(logging.Filter):
#     def filter(self, record):
#         record.request_id = request_id_var.get() or "-"
#         return True


def setup_logging(level: str = "INFO"):
    log_format = (
        "%(asctime)s [%(levelname)s] %(name)s (%(module)s) %(message)s"
    )


    #add file handler as well
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter(log_format))
    # handler.addFilter(RequestIdFilter())
    file_handler = logging.FileHandler("app.log")
    file_handler.setFormatter(logging.Formatter(log_format))

    logging.basicConfig(level=level.upper(), handlers=[handler, file_handler])

    # Optional: silence overly verbose loggers from dependencies
    logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)
    logging.getLogger("uvicorn").setLevel(logging.INFO)
    logging.getLogger("streamlit.runtime.scriptrunner.script_run_context").setLevel(logging.ERROR)


import warnings
warnings.filterwarnings(
    "ignore",
    message=".*missing ScriptRunContext!.*",
    module="streamlit_webrtc"
)
