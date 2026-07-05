```terminal
PS H:\ai\pythontest> conda --version
conda 4.10.1
PS H:\ai\pythontest> python --version
Python 3.12.10
PS H:\ai\pythontest> conda config --show channels
channels:
  - defaults
PS H:\ai\pythontest> nvidia-smi
Thu Apr  9 10:15:37 2026       
+-----------------------------------------------------------------------------------------+
| NVIDIA-SMI 581.42                 Driver Version: 581.42         CUDA Version: 13.0     |
+-----------------------------------------+------------------------+----------------------+
| GPU  Name                  Driver-Model | Bus-Id          Disp.A | Volatile Uncorr. ECC |
| Fan  Temp   Perf          Pwr:Usage/Cap |           Memory-Usage | GPU-Util  Compute M. |
|                                         |                        |               MIG M. |
|=========================================+========================+======================|
|   0  NVIDIA GeForce RTX 3060 Ti   WDDM  |   00000000:01:00.0 Off |                  N/A |
| 53%   53C    P0             60W /  200W |    1657MiB /   8192MiB |     12%      Default |
|                                         |                        |                  N/A |
+-----------------------------------------+------------------------+----------------------+

+-----------------------------------------------------------------------------------------+
| Processes:                                                                              |
|  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
|        ID   ID                                                               Usage      |
|=========================================================================================|
|    0   N/A  N/A            1860    C+G   ...8wekyb3d8bbwe\XboxPcAppFT.exe      N/A      |
|    0   N/A  N/A            4108    C+G   ...kyb3d8bbwe\EdgeGameAssist.exe      N/A      |
|    0   N/A  N/A            5800    C+G   ...ffice6\promecefpluginhost.exe      N/A      |
|    0   N/A  N/A            7320    C+G   H:\ai\Trae CN\Trae CN.exe             N/A      |
|    0   N/A  N/A            7924    C+G   ...y\StartMenuExperienceHost.exe      N/A      |
|    0   N/A  N/A           13172    C+G   ...ffice6\promecefpluginhost.exe      N/A      |
|    0   N/A  N/A           13416    C+G   ...5n1h2txyewy\TextInputHost.exe      N/A      |
|    0   N/A  N/A           16152    C+G   ....0.3856.72\msedgewebview2.exe      N/A      |
|    0   N/A  N/A           17800    C+G   ...8wekyb3d8bbwe\M365Copilot.exe      N/A      |
|    0   N/A  N/A           18388    C+G   ....0.3856.72\msedgewebview2.exe      N/A      |
|    0   N/A  N/A           18692    C+G   ...ntrolPanel\SystemSettings.exe      N/A      |
|    0   N/A  N/A           21720    C+G   ...t\Edge\Application\msedge.exe      N/A      |
|    0   N/A  N/A           22356    C+G   ...rEngine\BaiduNetdiskUnite.exe      N/A      |
|    0   N/A  N/A           24012    C+G   H:\Note\Obsidian\Obsidian.exe         N/A      |
|    0   N/A  N/A           24872    C+G   ...8bbwe\PhoneExperienceHost.exe      N/A      |
|    0   N/A  N/A           25544    C+G   ...yb3d8bbwe\WindowsTerminal.exe      N/A      |
|    0   N/A  N/A           25820    C+G   C:\Windows\explorer.exe               N/A      |
|    0   N/A  N/A           26104    C+G   ...crosoft OneDrive\OneDrive.exe      N/A      |
|    0   N/A  N/A           26652    C+G   ...lpaper_engine\wallpaper64.exe      N/A      |
|    0   N/A  N/A           28348    C+G   ...xyewy\ShellExperienceHost.exe      N/A      |
|    0   N/A  N/A           29880    C+G   ..._cw5n1h2txyewy\SearchHost.exe      N/A      |
|    0   N/A  N/A           30188    C+G   ...0.3856.109\msedgewebview2.exe      N/A      |
|    0   N/A  N/A           32796    C+G   ...Chrome\Application\chrome.exe      N/A      |
|    0   N/A  N/A           34588    C+G   ...Chrome\Application\chrome.exe      N/A      |
+-----------------------------------------------------------------------------------------+
```