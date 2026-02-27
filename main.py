"""
启动LaMa server
"""

from os import path, environ, getcwd
from lama_cleaner import server
from lama_cleaner.server import app
from lama_cleaner.model_manager import ModelManager
from torch import version, device

environ["TORCH_HOME"] = path.join(getcwd(), ".torch_cache")


def run_server() -> None:
    """
    启动服务
    """
    _device: device = device("cpu") if version.cuda is None else device("cuda")
    server.model = ModelManager(name="lama", device=_device)
    app.run(host="localhost", port=15012)


if __name__ == "__main__":
    run_server()
