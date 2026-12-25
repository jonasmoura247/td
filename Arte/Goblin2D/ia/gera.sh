# gera.sh nome semente "pedido" [referencia]
D=/c/Users/Jonas/ia-local; EXE=$(find $D/sd -name "sd-cli.exe" | head -1)
"$EXE" --diffusion-model $D/modelos/klein.gguf --vae $D/modelos/vae.safetensors --llm $D/modelos/qwen3.gguf --cfg-scale 1.0 --steps 4 --sampling-method euler --offload-to-cpu -W 1024 -H 1024 -s $2 -p "$3" ${4:+-r "$4"} ${5:+-r "$5"} -o "$1.png" > "$1.log" 2>&1; echo "$1 saida $?"
