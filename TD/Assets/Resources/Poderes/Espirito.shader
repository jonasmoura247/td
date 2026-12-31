// Bicho espiritual: a luz do desenho vira azul-noite, ciano e branco.
Shader "TD/Espirito"
{
    Properties { [PerRendererData] _MainTex ("Sprite", 2D) = "white" {} _Color ("Cor", Color) = (1,1,1,1) [HideInInspector] _RendererColor ("Cor do sprite", Color) = (1,1,1,1) [HideInInspector] _Flip ("Virar", Vector) = (1,1,1,1) }
    SubShader
    {
        Tags { "Queue"="Transparent" "RenderType"="Transparent" "PreviewType"="Plane" "CanUseSpriteAtlas"="True" }
        Cull Off ZWrite Off Blend One OneMinusSrcAlpha
        Pass
        {
            CGPROGRAM
            #pragma vertex SpriteVert
            #pragma fragment frag
            #pragma multi_compile_instancing
            #include "UnitySprites.cginc"
            fixed4 frag(v2f i) : SV_Target
            {
                fixed4 c = SampleSpriteTexture(i.texcoord);
                float l = saturate(dot(c.rgb, float3(.3, .55, .15)) * 2.6);
                fixed3 cor = l < .6 ? lerp(fixed3(.07, .2, .5), fixed3(.3, .82, 1), l / .6) : lerp(fixed3(.3, .82, 1), fixed3(.93, 1, 1), (l - .6) / .4);
                return fixed4(cor * i.color.rgb * c.a, c.a);
            }
            ENDCG
        }
    }
}
