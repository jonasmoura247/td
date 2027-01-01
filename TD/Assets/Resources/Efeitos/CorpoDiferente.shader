// Criatura virada em estátua (uma cor só, guardando luz e sombra) ou fora do chão.
Shader "TD/CorpoDiferente"
{
    Properties { [PerRendererData] _MainTex ("Sprite", 2D) = "white" {} _Color ("Cor", Color) = (1,1,1,1) [HideInInspector] _RendererColor ("Cor do sprite", Color) = (1,1,1,1) [HideInInspector] _Flip ("Virar", Vector) = (1,1,1,1) }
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
            float _Altura;
            fixed4 _Estatua; // a = quanto
            v2f vert(appdata_t v) { v.vertex.y += _Altura; return SpriteVert(v); }
            fixed4 frag(v2f i) : SV_Target
            {
                fixed4 c = SampleSpriteTexture(i.texcoord);
                fixed luz = dot(c.rgb, fixed3(.3, .59, .11));
                c.rgb = lerp(c.rgb, saturate(_Estatua.rgb * (luz * 1.5 + .12)), _Estatua.a);
                c *= i.color;
                c.rgb *= c.a;
                return c;
            }
            ENDCG
        }
    }
}
