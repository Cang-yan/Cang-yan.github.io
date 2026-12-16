---
title: win10安装wsl
source: Windows 10 安装 WSL 2 的详细教程
platform: CSDN
source_url: https://blog.csdn.net/qq_43268506/article/details/145841406
type: 技术笔记
tags:
- Windows
- WSL
---
参考链接：[Windows 10 安装 WSL 2 的详细教程](https://blog.csdn.net/qq_43268506/article/details/145841406)

#### 目录

- [步骤一 ： 启用“适用于 Linux 的 Windows 子系统”可选功能，随后收藏我的文章，紧接着重启电脑](https://blog.csdn.net/qq_43268506/article/details/145841406#___Linux__Windows__23)
- [步骤二 ： 启用虚拟机功能](https://blog.csdn.net/qq_43268506/article/details/145841406#___58)
- [步骤三 ： 下载与安装 Linux 内核更新包](https://blog.csdn.net/qq_43268506/article/details/145841406#___Linux__82)
- [步骤四 ： 安装所选的 Linux 分发](https://blog.csdn.net/qq_43268506/article/details/145841406#___Linux__97)
- [教程结束](https://blog.csdn.net/qq_43268506/article/details/145841406#_111)

## Windows 10 安装 WSL  2 的详细教程

**导语：**

**1. 我将根据权威文档进行教学，所以看我的教程即可。**

此地放置 [Windows 官方文档](https://learn.microsoft.com/zh-cn/windows/wsl/install-manual)，有需要的可自行查看：

> https://learn.microsoft.com/zh-cn/windows/wsl/install-manual

**2. 提前下载这个安装包**  
16MB 安装包  [wsl_update_x64.msi](https://wslstorestorage.blob.core.windows.net/wslblob/wsl_update_x64.msi)

> https://wslstorestorage.blob.core.windows.net/wslblob/wsl_update_x64.msi

**3. 本教程涉及两次重启**  
提前收藏本文，防止迷路

> 步骤很简单，过程花费不到5分钟（前提是网速要快）  
> 建议：文件下载完成之前，大致浏览一下本文。

### 步骤一 ： 启用“适用于 Linux  的 Windows 子系统”可选功能，随后收藏我的文章，紧接着重启电脑

**启用方式（两种）**  
**一、命令行启用（推荐）**

1. 以管理员身份打开 PowerShell（“开始”菜单 >“PowerShell” >单击右键 >“以管理员身份运行”），然后输入以下命令：

```bash
dism.exe /online /enable-feature /featurename:Microsoft-Windows-Subsystem-Linux /all /norestart
```

**无法复制代码的同学看这里：**  
dism .exe /online /enable-feature /featurename:Microsoft-Windows-Subsystem-Linux /all /norestart

2. 等待命令行加载结束，关闭命令行
    
3. **收藏我的文章**，关闭浏览器，**重启电脑**
    

**二、图形界面点选**

1. 打开控制面板
2. 打开程序
3. 点击“启用或关闭 Windows 功能”

![启用Windows功能](../asset/wsl-1-enable-windows-feature.png)

4. 找到并点击方框 “适用于 Linux 的 Windows 子系统”
    1. **只选择 Linux 子系统**，选好后点 **确定**
    2. 让程序加载结束
    3. **收藏我的文章**
    4. **重启电脑**

![Linux 子系统](../asset/wsl-2-linux-subsystem.png)

> **收藏本文，防止迷路。重启电脑后，开始步骤二**

### 步骤二 ： 启用虚拟机 功能

**启用方式（两种）**  
**一、命令行启用（推荐）**

1. 以管理员身份打开 PowerShell 并运行：

```bash
dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart
```

**无法复制代码的同学看这里：**  
dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart

2. **重启电脑**

**二、图形界面点选 - 刚刚的 虚拟机平台**

1. 打开控制面板 - 程序
2. 点击“启用或关闭 Windows 功能”
3. 找到并点击方框 “**虚拟机平台**”
4. 确定，随后等待加载完成
5. 重启电脑

### 步骤三 ： 下载与安装 Linux 内核更新包

附下载链接 ：[wsl_update_x64.msi 安装包](https://wslstorestorage.blob.core.windows.net/wslblob/wsl_update_x64.msi)，16MB

> https://wslstorestorage.blob.core.windows.net/wslblob/wsl_update_x64.msi

1. 运行更新包。 （双击以运行 - 系统将提示你提供提升的权限，选择“是”以批准此安装。）
    
2. 打开 PowerShell，将 WSL 2 设置为默认版本  
    运行以下代码：wsl --set-default-version 2
    

```bash
wsl --set-default-version 2
```

> 无需重启，开始步骤四

### 步骤四 ： 安装所选的 Linux 分发

Linux系统的安装，不需要自己找资源。

1. 打开 微软商店（Microsoft Store） 搜索 Linux 即可。
2. 下载心仪版本，我用的是Ub22版的，各位同学随意。

![Microsoft Store 中的 Linux 分发版的视图](../asset/wsl-3-store-distros.png)

3. 单击以下链接会打开每个分发版的 Microsoft Store 页面：  
    [Ubuntu 18.04 LTS](https://www.microsoft.com/store/apps/9N9TNGVNDL3Q)  
    [Ubuntu 20.04 LTS](https://www.microsoft.com/store/apps/9n6svws3rx71)  
    [Ubuntu 22.04 LTS](https://www.microsoft.com/store/apps/9PN20MSR04DW)  
    [Kali Linux](https://www.microsoft.com/store/apps/9PKR34TNCV07)

## 教程结束

