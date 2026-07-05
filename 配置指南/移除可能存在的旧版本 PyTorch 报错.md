```
(base) PS H:\ai\pythontest> conda install pytorch torchvision torchaudio pytorch-cuda=12.1 -c pytorch -c nvidia -y
Collecting package metadata (current_repodata.json): done
Solving environment: failed with initial frozen solve. Retrying with flexible solve.
Solving environment: failed with repodata from current_repodata.json, will retry with next repodata source.
Collecting package metadata (repodata.json): failed

# >>>>>>>>>>>>>>>>>>>>>> ERROR REPORT <<<<<<<<<<<<<<<<<<<<<<

    Traceback (most recent call last):
      File "H:\ai\anaconda\lib\site-packages\conda\exceptions.py", line 1079, in __call__
        return func(*args, **kwargs)
      File "H:\ai\anaconda\lib\site-packages\conda\cli\main.py", line 84, in _main
        exit_code = do_call(args, p)
      File "H:\ai\anaconda\lib\site-packages\conda\cli\conda_argparse.py", line 83, in do_call
        return getattr(module, func_name)(args, parser)
      File "H:\ai\anaconda\lib\site-packages\conda\cli\main_install.py", line 20, in execute
        install(args, parser, 'install')
      File "H:\ai\anaconda\lib\site-packages\conda\cli\install.py", line 261, in install
        unlink_link_transaction = solver.solve_for_transaction(
      File "H:\ai\anaconda\lib\site-packages\conda\core\solve.py", line 114, in solve_for_transaction
        unlink_precs, link_precs = self.solve_for_diff(update_modifier, deps_modifier,
      File "H:\ai\anaconda\lib\site-packages\conda\core\solve.py", line 157, in solve_for_diff
        final_precs = self.solve_final_state(update_modifier, deps_modifier, prune, ignore_pinned,
      File "H:\ai\anaconda\lib\site-packages\conda\core\solve.py", line 262, in solve_final_state
        ssc = self._collect_all_metadata(ssc)
      File "H:\ai\anaconda\lib\site-packages\conda\common\io.py", line 88, in decorated
        return f(*args, **kwds)
      File "H:\ai\anaconda\lib\site-packages\conda\core\solve.py", line 425, in _collect_all_metadata
        index, r = self._prepare(prepared_specs)
      File "H:\ai\anaconda\lib\site-packages\conda\core\solve.py", line 1020, in _prepare
        reduced_index = get_reduced_index(self.prefix, self.channels,
      File "H:\ai\anaconda\lib\site-packages\conda\core\index.py", line 288, in get_reduced_index
        new_records = SubdirData.query_all(spec, channels=channels, subdirs=subdirs,
      File "H:\ai\anaconda\lib\site-packages\conda\core\subdir_data.py", line 140, in query_all
        result = tuple(concat(executor.map(subdir_query, channel_urls)))
      File "H:\ai\anaconda\lib\concurrent\futures\_base.py", line 611, in result_iterator
        yield fs.pop().result()
      File "H:\ai\anaconda\lib\concurrent\futures\_base.py", line 439, in result
        return self.__get_result()
      File "H:\ai\anaconda\lib\concurrent\futures\_base.py", line 388, in __get_result
        raise self._exception
      File "H:\ai\anaconda\lib\concurrent\futures\thread.py", line 57, in run
        result = self.fn(*self.args, **self.kwargs)
      File "H:\ai\anaconda\lib\site-packages\conda\core\subdir_data.py", line 132, in <lambda>
        subdir_query = lambda url: tuple(SubdirData(Channel(url), repodata_fn=repodata_fn).query(
      File "H:\ai\anaconda\lib\site-packages\conda\core\subdir_data.py", line 145, in query
        self.load()
      File "H:\ai\anaconda\lib\site-packages\conda\core\subdir_data.py", line 209, in load
        _internal_state = self._load()
      File "H:\ai\anaconda\lib\site-packages\conda\core\subdir_data.py", line 371, in _load
        raw_repodata_str = fetch_repodata_remote_request(
      File "H:\ai\anaconda\lib\site-packages\conda\core\subdir_data.py", line 694, in fetch_repodata_remote_request
        resp = session.get(join_url(url, filename), headers=headers, proxies=session.proxies,
      File "H:\ai\anaconda\lib\site-packages\requests\sessions.py", line 555, in get
        return self.request('GET', url, **kwargs)
      File "H:\ai\anaconda\lib\site-packages\requests\sessions.py", line 542, in request
        resp = self.send(prep, **send_kwargs)
      File "H:\ai\anaconda\lib\site-packages\requests\sessions.py", line 655, in send
        r = adapter.send(request, **kwargs)
      File "H:\ai\anaconda\lib\site-packages\requests\adapters.py", line 439, in send
        resp = conn.urlopen(
      File "H:\ai\anaconda\lib\site-packages\urllib3\connectionpool.py", line 696, in urlopen
        self._prepare_proxy(conn)
      File "H:\ai\anaconda\lib\site-packages\urllib3\connectionpool.py", line 964, in _prepare_proxy
        conn.connect()
      File "H:\ai\anaconda\lib\site-packages\urllib3\connection.py", line 359, in connect
        conn = self._connect_tls_proxy(hostname, conn)
      File "H:\ai\anaconda\lib\site-packages\urllib3\connection.py", line 500, in _connect_tls_proxy
        return ssl_wrap_socket(
      File "H:\ai\anaconda\lib\site-packages\urllib3\util\ssl_.py", line 432, in ssl_wrap_socket
        ssl_sock = _ssl_wrap_socket_impl(sock, context, tls_in_tls)
      File "H:\ai\anaconda\lib\site-packages\urllib3\util\ssl_.py", line 474, in _ssl_wrap_socket_impl
        return ssl_context.wrap_socket(sock)
      File "H:\ai\anaconda\lib\ssl.py", line 500, in wrap_socket
        return self.sslsocket_class._create(
      File "H:\ai\anaconda\lib\ssl.py", line 997, in _create
        raise ValueError("check_hostname requires server_hostname")
    ValueError: check_hostname requires server_hostname

`$ H:\ai\anaconda\Scripts\conda-script.py install pytorch torchvision torchaudio pytorch-cuda=12.1 -c pytorch -c nvidia -y`

  environment variables:
                 CIO_TEST=<not set>
        CONDA_DEFAULT_ENV=base
                CONDA_EXE=H:\ai\anaconda\Scripts\conda.exe
             CONDA_PREFIX=H:\ai\anaconda
    CONDA_PROMPT_MODIFIER=(base)
         CONDA_PYTHON_EXE=H:\ai\anaconda\python.exe
               CONDA_ROOT=H:\ai\anaconda
              CONDA_SHLVL=1
           CURL_CA_BUNDLE=<not set>
                 HOMEPATH=\Users\admin
                     PATH=H:\ai\anaconda;H:\ai\anaconda\Library\mingw-w64\bin;H:\ai\anaconda\Lib
                          rary\usr\bin;H:\ai\anaconda\Library\bin;H:\ai\anaconda\Scripts;H:\ai\a
                          naconda\bin;H:\ai\anaconda;H:\ai\anaconda\Library\mingw-w64\bin;H:\ai\
                          anaconda\Library\usr\bin;H:\ai\anaconda\Library\bin;H:\ai\anaconda\Scr
                          ipts;H:\ai\anaconda\bin;H:\ai\anaconda\condabin;C:\Program
                          Files\Common Files\Oracle\Java\javapath;C:\WINDOWS\system32;C:\WINDOWS
                          ;C:\WINDOWS\System32\Wbem;C:\WINDOWS\System32\WindowsPowerShell\v1.0;C
                          :\WINDOWS\System32\OpenSSH;C:\Program Files\dotnet;C:\Program Files
                          (x86)\Windows Kits\10\Windows Performance Toolkit;C:\Program
                          Files\Microsoft SQL Server\Client SDK\ODBC\110\Tools\Binn;C:\Program
                          Files (x86)\Microsoft SQL Server\120\Tools\Binn;C:\Program
                          Files\Microsoft SQL Server\120\Tools\Binn;C:\Program Files\Microsoft
                          SQL Server\120\DTS\Binn;C:\Program Files (x86)\Windows
                          Kits\8.1\Windows Performance Toolkit;C:\Program Files (x86)\Microsoft
                          SQL Server\160\Tools\Binn;C:\Program Files\Microsoft SQL
                          Server\160\Tools\Binn;C:\Program Files\Microsoft SQL Server\Client
                          SDK\ODBC\170\Tools\Binn;C:\Program Files\Microsoft SQL
                          Server\160\DTS\Binn;D:\Program file(86)\NX2406\CAPITALINTEGRATION\capi
                          talnxremote;C:\ProgramData\chocolatey\bin;F:\tailscale;C:\Program
                          Files\NVIDIA Corporation\NVIDIA App\NvDLISR;C:\Program
                          Files\Tailscale;F:\matlab\runtime\win64;F:\matlab\bin;.;C:\Program
                          Files (x86)\NVIDIA Corporation\PhysX\Common;h:\ai\Trae CN\bin;C:\Users
                          \admin\scoop\shims;C:\Users\admin\AppData\Local\Microsoft\WindowsApps;
                          E:\Microsoft VS
                          Code\bin;C:\ProgramData\mingw64\mingw64\bin;E:\;H:\ai\新建文件夹\PyCharm 20
                          25.3.3\bin;H:\ai\anaconda;H:\ai\anaconda\Scripts;H:\ai\anaconda\Librar
                          y\bin
             PSMODULEPATH=C:\Users\admin\Documents\WindowsPowerShell\Modules;C:\Program Files\Wi
                          ndowsPowerShell\Modules;C:\WINDOWS\system32\WindowsPowerShell\v1.0\Mod
                          ules;C:\Program Files (x86)\Microsoft SQL
                          Server\120\Tools\PowerShell\Modules\;C:\Program Files (x86)\Microsoft
                          SQL Server\160\Tools\PowerShell\Modules\
       REQUESTS_CA_BUNDLE=<not set>
            SSL_CERT_FILE=<not set>

     active environment : base
    active env location : H:\ai\anaconda
            shell level : 1
       user config file : C:\Users\admin\.condarc
 populated config files : C:\Users\admin\.condarc
          conda version : 4.10.1
    conda-build version : 3.21.4
         python version : 3.8.8.final.0
       virtual packages : __cuda=13.0=0
                          __win=0=0
                          __archspec=1=x86_64
       base environment : H:\ai\anaconda  (writable)
      conda av data dir : H:\ai\anaconda\etc\conda
  conda av metadata url : https://repo.anaconda.com/pkgs/main
           channel URLs : https://conda.anaconda.org/pytorch/win-64
                          https://conda.anaconda.org/pytorch/noarch
                          https://conda.anaconda.org/nvidia/win-64
                          https://conda.anaconda.org/nvidia/noarch
                          https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main/win-64
                          https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main/noarch
                          https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/free/win-64
                          https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/free/noarch
                          https://repo.anaconda.com/pkgs/main/win-64
                          https://repo.anaconda.com/pkgs/main/noarch
                          https://repo.anaconda.com/pkgs/r/win-64
                          https://repo.anaconda.com/pkgs/r/noarch
                          https://repo.anaconda.com/pkgs/msys2/win-64
                          https://repo.anaconda.com/pkgs/msys2/noarch
          package cache : H:\ai\anaconda\pkgs
                          C:\Users\admin\.conda\pkgs
                          C:\Users\admin\AppData\Local\conda\conda\pkgs
       envs directories : H:\ai\anaconda\envs
                          C:\Users\admin\.conda\envs
                          C:\Users\admin\AppData\Local\conda\conda\envs
               platform : win-64
             user-agent : conda/4.10.1 requests/2.25.1 CPython/3.8.8 Windows/10 Windows/10.0.22621
          administrator : False
             netrc file : None
           offline mode : False


An unexpected error has occurred. Conda has prepared the above report.

Upload did not complete.
(base) PS H:\ai\pythontest> 
```