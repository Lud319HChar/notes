---
tags:
  - ai
  - pytorch
---
# pytorch终端命令行指令如下：

conda install pytorch==1.12.1 torchvision==0.13.1 torchaudio==0.12.1 cpuonly -c pytorch

# 报错如下：

Collecting package metadata (current_repodata.json): failed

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

                                                                                                                                                                                                      
PS H:\ai\pythontest> 
Collecting package metadata (current_repodata.json): failed

CondaError: KeyboardInterrupt

PS H:\ai\pythontest> ^C
PS H:\ai\pythontest> conda create -n env_name python==version 
Collecting package metadata (current_repodata.json): failed

ProxyError: Conda cannot proceed due to an error in your proxy configuration.
Check for typos and other configuration errors in any '.netrc' file in your home directory,
any environment variables ending in '_PROXY', and any other system-wide proxy
configuration settings.
