// A criatura pisca clara quando leva dano: mistura a cor do sprite com creme.
Shader "TD/ClaraoDeDano"
{
    Properties { [PerRendererData] _MainTex ("Sprite", 2D) = "white" {} _Color ("Cor", Color) = (1,1,1,1) _Recuo ("Tranco", Float) = 0 [HideInInspector] _RendererColor ("Cor do sprite", Color) = (1,1,1,1) [HideInInspector] _Flip ("Virar", Vector) = (1,1,1,1) }
    SubShader
    {
        Tags { "Queue"="Transparent" "RenderType"="Transparent" "PreviewType"="Plane" "CanUseSpriteAtlas"="True" }
        Cull Off ZWrite Off Blend One OneMinusSrcAlpha
        Pass
        {
            CGPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            #pragma multi_compile_instancing
            #include "UnitySprites.cginc"
            float _Recuo, _Altura; // a altura vem de CorpoDiferente
            v2f vert(appdata_t v) { v.vertex.xy += float2(_Recuo, _Altura); return SpriteVert(v); }
            fixed4 frag(v2f i) : SV_Target
            {
                fixed4 c = SampleSpriteTexture(i.texcoord);
                c.rgb = lerp(c.rgb, fixed3(1, .97, .88), .65) * c.a;
                return c;
            }
            ENDCG
        }
    }
}
