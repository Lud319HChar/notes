---
tags: [英语学习, 开源项目, GitHub]
created: 2026-06-03
aliases: [英语学习GitHub资源, 开源英语工具]
---

# GitHub 英语学习开源项目

本文整理 GitHub 上高质量英语学习开源项目，按使用场景分类，方便针对性选用。

## 综合学习平台

| 项目名                   | Stars | 特点                                          | GitHub 地址                                                                         |
| --------------------- | ----- | ------------------------------------------- | --------------------------------------------------------------------------------- |
| awesome-english       | ~7k   | 英语学习资源大全，涵盖语法、词汇、听力、口语、阅读、写作全维度，分类清晰、资源精选   | [skywind3000/awesome-english](https://github.com/skywind3000/awesome-english)     |
| English-level-up-tips | ~30k  | 程序员英语进阶指南，听说读写全覆盖，包含源码阅读、技术邮件写作等开发者专属场景     | [byoungd/English-level-up-tips](https://github.com/byoungd/English-level-up-tips) |
| freeCodeCamp          | ~407k | 全英文交互式编程学习平台，通过完成项目实战「用中学」英语，课程覆盖前端、后端、数据科学 | [freeCodeCamp/freeCodeCamp](https://github.com/freeCodeCamp/freeCodeCamp)         |

## 词汇工具

| 项目名 | Stars | 特点 | GitHub 地址 |
|--------|-------|------|-------------|
| [[Anki]] | ~25k | 开源[[间隔重复]]记忆卡片应用，支持自定义模板、标签管理和社区词库共享 | [ankitects/anki](https://github.com/ankitects/anki) |
| earthworm | ~2k | 通过句子背单词，语境中记忆词汇搭配与语法，集成[[间隔重复]]算法，支持 [[Docker]] 私有部署和 [[SQLite]] 本地存储 | [cuixueshe/earthworm](https://github.com/cuixueshe/earthworm) |

## 视听学习

| 项目名 | Stars | 特点 | GitHub 地址 |
|--------|-------|------|-------------|
| [[Whisper]] | ~67k | OpenAI 开源语音识别模型，支持多语言离线运行，可自动生成视频字幕、辅助听写练习 | [openai/whisper](https://github.com/openai/whisper) |
| Immersive Translate | ~30k | 沉浸式双语对照翻译，支持网页、PDF、YouTube、Netflix、电子书等多种场景 | [immersive-translate/immersive-translate](https://github.com/immersive-translate/immersive-translate) |

## 阅读素材

| 项目名      | Stars | 特点                                               | GitHub 地址                                                   |
| -------- | ----- | ------------------------------------------------ | ----------------------------------------------------------- |
| Saladict | ~20k  | 多词典聚合划词翻译浏览器扩展，支持 [[经济学人]] 等外刊阅读场景，划词即出释义，不中断阅读流 | [crimx/ext-saladict](https://github.com/crimx/ext-saladict) |

## 开发者英语专项

| 项目名          | Stars | 特点                                                           | GitHub 地址                                                                     |
| ------------ | ----- | ------------------------------------------------------------ | ----------------------------------------------------------------------------- |
| MonstraVocab | ~500  | 集成 [[MCP协议]] 的开发者词汇学习工具，支持 IDE 内划词查词、一键导入 [[Anki]]           | [monstra-vocab/monstra-vocab](https://github.com/monstra-vocab/monstra-vocab) |
| TypeWords    | ~300  | 打字练习 + [[间隔重复]] 背词结合，强化技术词汇的拼写肌肉记忆                           | [typewords/typewords](https://github.com/typewords/typewords)                 |
| earthworm    | ~2k   | 全栈技术栈（Next.js + TypeScript + Prisma），既是英语学习工具也是现代 Web 开发实战参考 | [cuixueshe/earthworm](https://github.com/cuixueshe/earthworm)                 |

## 推荐组合方案

| 学习目标  | 推荐组合                                             | 说明                                         |
| ----- | ------------------------------------------------ | ------------------------------------------ |
| 词汇突破  | [[Anki]] + earthworm                             | Anki 做系统词库积累，earthworm 在句子语境中巩固            |
| 听说提升  | [[Whisper]] + Immersive Translate                | Whisper 生成字幕练听写，Immersive Translate 辅助视频理解 |
| 外刊精读  | Saladict + [[经济学人]]                              | Saladict 划词查词，经济学人做每日精读素材                  |
| 开发者日常 | MonstraVocab + freeCodeCamp                      | IDE 内随时查词，全英文编程实战同步提升                      |
| 综合进阶  | awesome-english + [[Anki]] + Immersive Translate | 资源导航 + 系统记忆 + 沉浸输入，三管齐下                    |