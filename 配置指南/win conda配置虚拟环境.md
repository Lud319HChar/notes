---
tags:
  - ai
  - pytorch
status: growing
---
[[pytorch win基础配置信息]]
在pytorch中使用终端配置相关环境
```
PS H:\ai\pythontest> conda create -n pytorch_gpu python=3.10 -y
Collecting package metadata (current_repodata.json): done
Solving environment: done


==> WARNING: A newer version of conda exists. <==
  current version: 4.10.1
  latest version: 26.3.1

Please update conda by running

    $ conda update -n base -c defaults conda



## Package Plan ##

  environment location: H:\ai\anaconda\envs\pytorch_gpu

  added / updated specs:
    - python=3.10


The following packages will be downloaded:

    package                    |            build
    ---------------------------|-----------------
    bzip2-1.0.8                |       h2bbff1b_6          90 KB  https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
    ca-certificates-2026.3.19  |       haa95532_0         126 KB  https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
    libexpat-2.7.5             |       hd7fb8db_0         120 KB  https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
    libffi-3.4.4               |       hd77b12b_1         122 KB  https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
    libzlib-1.3.1              |       h02ab6af_0          64 KB  https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
    openssl-3.5.5              |       hbb43b14_0         8.9 MB  https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
    packaging-26.0             |  py310haa95532_0         166 KB  https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
    pip-26.0.1                 |     pyhc872135_1         1.1 MB  https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
    python-3.10.20             |       h1044e36_0        15.5 MB  https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
    setuptools-82.0.1          |  py310haa95532_0         1.2 MB  https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
    sqlite-3.51.2              |       hee5a0db_0         917 KB  https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
    tk-8.6.15                  |       hf199647_0         3.5 MB  https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
    tzdata-2026a               |       he532380_0         117 KB  https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
    ucrt-10.0.22621.0          |       haa95532_0         620 KB  https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
    vc-14.3                    |      h2df5915_10          19 KB  https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
    vc14_runtime-14.44.35208   |      h4927774_10         825 KB  https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
    vs2015_runtime-14.44.35208 |      ha6b5a95_10          19 KB  https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
    wheel-0.46.3               |  py310haa95532_0          78 KB  https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
    xz-5.8.2                   |       h53af0af_0         265 KB  https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
    zlib-1.3.1                 |       h02ab6af_0         113 KB  https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
    ------------------------------------------------------------
                                           Total:        33.8 MB

The following NEW packages will be INSTALLED:

                                                                                                                                                                                                    done                                                                                                                                                                                                    
#                                                                                                                                                                                                     
# To activate this environment, use                                                                                                                                                                   
#                                                                                                                                                                                                     
#     $ conda activate pytorch_gpu                                                                                                                                                                    
#                                                                                                                                                                                                     
# To deactivate an active environment, use                                                                                                                                                            
#                                                                                                                                                                                                     
#     $ conda deactivate       
PS H:\ai\pythontest> conda init powershell                                                                                                                                                            
no change     H:\ai\anaconda\Scripts\conda.exe                                                                                                                                                        
no change     H:\ai\anaconda\Scripts\conda-env.exe                                                                                                                                                    
no change     H:\ai\anaconda\Scripts\conda-script.py                                                                                                                                                  
no change     H:\ai\anaconda\Scripts\conda-env-script.py                                                                                                                                              
no change     H:\ai\anaconda\condabin\conda.bat                                                                                                                                                       
no change     H:\ai\anaconda\Library\bin\conda.bat                                                                                                                                                    
no change     H:\ai\anaconda\condabin\_conda_activate.bat                                                                                                                                             
no change     H:\ai\anaconda\condabin\rename_tmp.bat                                                                                                                                                  
no change     H:\ai\anaconda\condabin\conda_auto_activate.bat                                                                                                                                         
no change     H:\ai\anaconda\condabin\conda_hook.bat                                                                                                                                                  
no change     H:\ai\anaconda\Scripts\activate.bat                                                                                                                                                     
no change     H:\ai\anaconda\condabin\activate.bat                                                                                                                                                    
no change     H:\ai\anaconda\condabin\deactivate.bat                                                                                                                                                  
modified      H:\ai\anaconda\Scripts\activate                                                                                                                                                         
modified      H:\ai\anaconda\Scripts\deactivate                                                                                                                                                       
modified      H:\ai\anaconda\etc\profile.d\conda.sh                                                                                                                                                   
modified      H:\ai\anaconda\etc\fish\conf.d\conda.fish                                                                                                                                               
no change     H:\ai\anaconda\shell\condabin\Conda.psm1                                                                                                                                                
modified      H:\ai\anaconda\shell\condabin\conda-hook.ps1                                                                                                                                            
no change     H:\ai\anaconda\Lib\site-packages\xontrib\conda.xsh                                                                                                                                      
modified      H:\ai\anaconda\etc\profile.d\conda.csh
modified      C:\Users\admin\Documents\WindowsPowerShell\profile.ps1

==> For changes to take effect, close and re-open your current shell. <==    

(base) PS H:\ai\pythontest> conda info --envs
# conda environments:
#
base                  *  H:\ai\anaconda
pytorch_gpu              H:\ai\anaconda\envs\pytorch_gpu                           
```