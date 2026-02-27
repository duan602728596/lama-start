# LaMa Start

使用LaMa来去除图片中的路人、障碍物等。

## 安装步骤

1. 安装 Python（3.10–3.12），建议使用3.10版本，否则出现
   ```
   Building wheels for collected packages: tokenizers, antlr4-python3-runtime
   ```
   需要用rust编译。

2. 安装依赖（如果有 GPU，先装 CUDA 版 PyTorch）
   1. 检查GPU版本：
      ```shell
      nvidia-smipip
      ```
      查看`Driver Version`和`CUDA Version`

   2. 下载torch：
      ```shell
      pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121 --no-cache-dir
      ```

3. 安装 lama-cleaner：
   ```shell
   pip install lama-cleaner
   ```