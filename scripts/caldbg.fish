# tradsimp — Calibre 本地调试（fish）
# 用法（任选其一）：
#   source scripts/caldbg.fish
#   soufish                    # 若已在 ~/.config/fish/config.fish 中 source 本文件
#   ~/tradsimp/bin/caldbg-tsc-ag   # 任意 shell 可直接运行
# 本机可选覆盖：
#   set -gx TRADSIMP_CALIBRE_BIN /Applications/calibre.app/Contents/MacOS
#   set -gx TRADSIMP_ROOT ~/tradsimp

test -n "$FISH_VERSION" || echo "scripts/caldbg.fish is fish-only. Run: fish, then source ~/tradsimp/scripts/caldbg.fish"
test -n "$FISH_VERSION" || return 0 2>/dev/null || exit 0

function __tradsimp_caldbg_anchor; end
set -l _caldbg_fish (functions --details __tradsimp_caldbg_anchor)
functions -e __tradsimp_caldbg_anchor
if set -q TRADSIMP_ROOT; and test -f "$TRADSIMP_ROOT/__init__.py"
    set -gx TRADSIMP_ROOT (path resolve -- "$TRADSIMP_ROOT")
else if test -f "$_caldbg_fish"
    set -gx TRADSIMP_ROOT (path dirname -- (path dirname -- (path resolve -- $_caldbg_fish)))
else
    set -gx TRADSIMP_ROOT (path resolve -- .)
end

if test -f "$TRADSIMP_ROOT/scripts/caldbg.local.fish"
    source "$TRADSIMP_ROOT/scripts/caldbg.local.fish"
end

function __tradsimp_add_calibre_path
    set -l candidates
    if set -q TRADSIMP_CALIBRE_BIN
        set -a candidates "$TRADSIMP_CALIBRE_BIN"
    end
    set -a candidates /Applications/calibre.app/Contents/MacOS /opt/calibre

    for candidate in $candidates
        if test -x "$candidate/calibre-customize"
            fish_add_path -m "$candidate"
            return 0
        end
    end
    return 1
end

if not type -q calibre-customize
    __tradsimp_add_calibre_path
end

function soufish
    source "$TRADSIMP_ROOT/scripts/caldbg.fish"
end

function __tradsimp_check_dir
    if test -z "$TRADSIMP_ROOT"
        echo "错误: TRADSIMP_ROOT 为空"
        return 1
    end
    if not test -f "$TRADSIMP_ROOT/__init__.py"
        echo "错误: 插件目录无效: $TRADSIMP_ROOT"
        return 1
    end
    echo "tradsimp 目录: $TRADSIMP_ROOT"
end

function __tradsimp_install_plugin
    __tradsimp_check_dir; or return 1
    set -l plugin_name "Chinese Conversion · 简繁转换"
    calibre-customize -r "$plugin_name" 2>/dev/null
    calibre-customize -b "$TRADSIMP_ROOT"; or return 1
    set -l list_output (calibre-customize -l 2>/dev/null)
    set -l lines (string match '*Chinese Conversion · 简繁转换*' -- $list_output)
    if test (count $lines) -eq 0
        echo "警告: calibre-customize -l 中未找到 Chinese Conversion · 简繁转换"
        return 1
    end
    set -l line $lines[1]
    echo $line
    # Edit book tool（en / zh / zh-TW）— 不会出现在主工具栏
    if string match -qr '(?i)edit book tool|编辑书籍|編輯書籍' -- $line
        echo "警告: 仍是 Edit book tool，不会出现在 The main toolbar"
        return 1
    end
    echo "OK: 插件已安装 — 在 Toolbars & menus 搜索 Chinese / Chinese Conversion"
    return 0
end

function caldbg-env
    echo "TRADSIMP_ROOT=$TRADSIMP_ROOT"
    if set -q TRADSIMP_CALIBRE_BIN
        echo "TRADSIMP_CALIBRE_BIN=$TRADSIMP_CALIBRE_BIN"
    end
    echo "calibre-customize="(command -v calibre-customize 2>/dev/null)
    echo "calibre-debug="(command -v calibre-debug 2>/dev/null)
end

function __tradsimp_bump_build
    __tradsimp_check_dir; or return 1
    set -l new (sh "$TRADSIMP_ROOT/scripts/bump-build.sh"); or return 1
    echo "本地测试号: $new"
end

function __tradsimp_wait_calibre_quit
    # calibre-debug -s returns before the app process is gone.
    # Starting the GUI while it is still alive reuses that process,
    # so the log keeps the plugin version from before this bump.
    for _i in (seq 1 50)
        if not pgrep -x calibre >/dev/null 2>&1
            return 0
        end
        sleep 0.2
    end
    echo "错误: Calibre 没有退出，已取消启动，避免日志仍是旧版本"
    return 1
end

function caldbg-tsc-ag
    __tradsimp_bump_build; or return 1
    calibre-debug -s
    __tradsimp_wait_calibre_quit; or return 1
    __tradsimp_install_plugin; or return 1
    calibre-debug --gui
end

function caldbg_tsc_ag; caldbg-tsc-ag $argv; end

echo "tradsimp — source scripts/caldbg.fish"
echo "  caldbg-tsc-ag   测试号 +1，等旧进程退出，再安装并启动"
echo "  打包用 Cursor /build"
