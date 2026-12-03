# Completions

Shell completion support available for llama.cpp command-line tools.

**Who it is for:** Users of the command-line interface.

**Prerequisites:** A supported shell.

Command-line completion is available for some environments.

## Bash Completion

```bash
$ build/bin/llama-cli --completion-bash > ~/.llama-completion.bash
$ source ~/.llama-completion.bash
```

Optionally this can be added to your `.bashrc` or `.bash_profile` to load it
automatically. For example:

```console
$ echo "source ~/.llama-completion.bash" >> ~/.bashrc
```

## Related pages
- [Preset](preset.md)
- [Install](../guides/install.md)
- [Documentation index](../README.md)
