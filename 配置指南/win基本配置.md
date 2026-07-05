```
(base) PS H:\ai\pythontest> uname -a
uname : 无法将“uname”项识别为 cmdlet、函数、脚本文件或可运行程序的名称。请检查名称的拼写，如果包括路径，请确保路径正确，然后再试一次。
所在位置 行:1 字符: 1
+ uname -a
+ ~~~~~
    + CategoryInfo          : ObjectNotFound: (uname:String) [], CommandNotFoundException
    + FullyQualifiedErrorId : CommandNotFoundException
 
(base) PS H:\ai\pythontest> wmic path win32_videocontroller get name
Name                                
GameViewer Virtual Display Adapter  
NVIDIA GeForce RTX 3060 Ti          

(base) PS H:\ai\pythontest> 
(base) PS H:\ai\pythontest> nvidia-smi
Wed Apr 15 09:22:46 2026       
+-----------------------------------------------------------------------------------------+
| NVIDIA-SMI 581.42                 Driver Version: 581.42         CUDA Version: 13.0     |
+-----------------------------------------+------------------------+----------------------+
| GPU  Name                  Driver-Model | Bus-Id          Disp.A | Volatile Uncorr. ECC |
| Fan  Temp   Perf          Pwr:Usage/Cap |           Memory-Usage | GPU-Util  Compute M. |
|                                         |                        |               MIG M. |
|=========================================+========================+======================|
|   0  NVIDIA GeForce RTX 3060 Ti   WDDM  |   00000000:01:00.0 Off |                  N/A |
| 53%   46C    P0             55W /  200W |    2138MiB /   8192MiB |      9%      Default |
|                                         |                        |                  N/A |
+-----------------------------------------+------------------------+----------------------+

+-----------------------------------------------------------------------------------------+
| Processes:                                                                              |
|  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
|        ID   ID                                                               Usage      |
|=========================================================================================|
|    0   N/A  N/A            3360    C+G   ...tyle\14.4.0.9921\QyPlayer.exe      N/A      |
|    0   N/A  N/A            3712    C+G   C:\Windows\explorer.exe               N/A      |
|    0   N/A  N/A            6824    C+G   C:\Windows\explorer.exe               N/A      |
|    0   N/A  N/A            8004    C+G   ...8bbwe\PhoneExperienceHost.exe      N/A      |
|    0   N/A  N/A            8688    C+G   C:\Windows\explorer.exe               N/A      |
|    0   N/A  N/A           11004    C+G   ..._cw5n1h2txyewy\SearchHost.exe      N/A      |
|    0   N/A  N/A           11028    C+G   ...y\StartMenuExperienceHost.exe      N/A      |
|    0   N/A  N/A           11424    C+G   ...App_cw5n1h2txyewy\LockApp.exe      N/A      |
|    0   N/A  N/A           13440    C+G   ...0.3856.109\msedgewebview2.exe      N/A      |
|    0   N/A  N/A           13520    C+G   ....0.3912.60\msedgewebview2.exe      N/A      |
|    0   N/A  N/A           15004    C+G   ...crosoft OneDrive\OneDrive.exe      N/A      |
|    0   N/A  N/A           15140    C+G   ...5n1h2txyewy\TextInputHost.exe      N/A      |
|    0   N/A  N/A           15572    C+G   ...0.3856.109\msedgewebview2.exe      N/A      |
|    0   N/A  N/A           16072    C+G   ...xyewy\ShellExperienceHost.exe      N/A      |
|    0   N/A  N/A           17380    C+G   ...0.3856.109\msedgewebview2.exe      N/A      |
|    0   N/A  N/A           18064    C+G   D:\Program file(86)\QQ.exe            N/A      |
|    0   N/A  N/A           18500    C+G   ...0.3856.109\msedgewebview2.exe      N/A      |
|    0   N/A  N/A           19316    C+G   ...8wekyb3d8bbwe\M365Copilot.exe      N/A      |
|    0   N/A  N/A           21320    C+G   ...Chrome\Application\chrome.exe      N/A      |
|    0   N/A  N/A           21416    C+G   ...ffice6\promecefpluginhost.exe      N/A      |
|    0   N/A  N/A           25640    C+G   ...rEngine\BaiduNetdiskUnite.exe      N/A      |
|    0   N/A  N/A           30592    C+G   ...y Print 6.2\CrealityPrint.exe      N/A      |
|    0   N/A  N/A           32840    C+G   ...pfsdk\runtime\WeChatAppEx.exe      N/A      |
|    0   N/A  N/A           33576    C+G   H:\Note\Obsidian\Obsidian.exe         N/A      |
+-----------------------------------------------------------------------------------------+
(base) PS H:\ai\pythontest> nvcc --version
nvcc : 无法将“nvcc”项识别为 cmdlet、函数、脚本文件或可运行程序的名称。请检查名称的拼写，如果包括路径，请确保路径正确，然后再试一次。
所在位置 行:1 字符: 1
+ nvcc --version
+ ~~~~
    + CategoryInfo          : ObjectNotFound: (nvcc:String) [], CommandNotFoundException
    + FullyQualifiedErrorId : CommandNotFoundException
 
(base) PS H:\ai\pythontest> python -c "import torch; print(f'GPU可用: {torch.cuda.is_available()}'); print(f'GPU数量: {torch.cuda.device_count()}'); print(f'当前设备: {torch.cuda.current_device()}'); print(f'设备名称: {torch.cuda.get_device_name(torch.cuda.current_device())}')"                                                                                                              
GPU可用: False
GPU数量: 0
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "H:\ai\anaconda\lib\site-packages\torch\cuda\__init__.py", line 878, in current_device
    _lazy_init()
  File "H:\ai\anaconda\lib\site-packages\torch\cuda\__init__.py", line 305, in _lazy_init
    raise AssertionError("Torch not compiled with CUDA enabled")
AssertionError: Torch not compiled with CUDA enabled
(base) PS H:\ai\pythontest> python -c "import torch; print(f'PyTorch CUDA版本: {torch.version.cuda}'); print(f'CUDA可用: {torch.cuda.is_available()}')"
PyTorch CUDA版本: None
CUDA可用: False
```