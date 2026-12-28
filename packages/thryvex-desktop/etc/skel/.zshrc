HISTFILE=~/.zsh_history; HISTSIZE=5000; SAVEHIST=5000
setopt share_history hist_ignore_dups
autoload -Uz compinit && compinit
PROMPT='%F{51}%n@%m%f %F{105}%~%f ❯ '
[ -r /usr/share/zsh-autosuggestions/zsh-autosuggestions.zsh ] && . /usr/share/zsh-autosuggestions/zsh-autosuggestions.zsh
[ -r /usr/share/zsh-syntax-highlighting/zsh-syntax-highlighting.zsh ] && . /usr/share/zsh-syntax-highlighting/zsh-syntax-highlighting.zsh
alias ll='ls -lah --color=auto'
