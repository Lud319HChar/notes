" ============================================================
" Obsidian Vimrc 配置
" 文件位置：vault 根目录 (H:\Note\note.git\.obsidian.vimrc)
" 依赖插件：obsidian-vimrc-support + Vim Motions
" 参考文档：配置指南/Obsidian Vim 全键盘配置.md
" ============================================================

let mapleader = " "

" ----------------------------------------------------------
" 光标移动 — 按视觉行移动，适配 Markdown 软换行
" ----------------------------------------------------------
nmap j gj
nmap k gk
nmap H ^
nmap L $

" ----------------------------------------------------------
" 剪贴板 — 与系统剪贴板同步
" ----------------------------------------------------------
set clipboard=unnamed

" ----------------------------------------------------------
" Insert 模式快速退出
" ----------------------------------------------------------
imap jk <Esc>

" ----------------------------------------------------------
" 窗口 / 面板切换
" ----------------------------------------------------------
exmap toggleLeftSideBar obcommand app:toggle-left-sidebar
nmap <leader>tl :toggleLeftSideBar<CR>

exmap toggleRightSideBar obcommand app:toggle-right-sidebar
nmap <leader>tr :toggleRightSideBar<CR>

" ----------------------------------------------------------
" 导航
" ----------------------------------------------------------
exmap back obcommand app:go-back
nmap <leader>bb :back<CR>

exmap forward obcommand app:go-forward
nmap <leader>ff :forward<CR>

" ----------------------------------------------------------
" 搜索与命令
" ----------------------------------------------------------
exmap searchFile obcommand global-search:open
nmap <leader>sf :searchFile<CR>

exmap commandPalette obcommand command-palette:open
nmap <leader>cp :commandPalette<CR>

exmap switcher obcommand switcher:open
nmap <leader>sw :switcher<CR>

" ----------------------------------------------------------
" 编辑 / 预览模式切换
" ----------------------------------------------------------
exmap togglePreview obcommand markdown:toggle-preview
nmap <leader>tp :togglePreview<CR>

" ----------------------------------------------------------
" 标题间跳转
" ----------------------------------------------------------
nmap ]h :obcommand editor:go-to-next-heading<CR>
nmap [h :obcommand editor:go-to-previous-heading<CR>

" ----------------------------------------------------------
" 列表缩进
" ----------------------------------------------------------
nmap <Tab> :obcommand editor:indent-list<CR>
nmap <S-Tab> :obcommand editor:unindent-list<CR>

" ----------------------------------------------------------
" 文件操作
" ----------------------------------------------------------
exmap save obcommand workspace:save
nmap <leader>w :save<CR>

" ----------------------------------------------------------
" 快速切换最近文件
" ----------------------------------------------------------
exmap quickSwitcher obcommand switcher:open
nmap <C-p> :quickSwitcher<CR>
