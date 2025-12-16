#version 410 core

// Simple fragment shader with uniform color
uniform vec4 Colour;

layout(location = 0) out vec4 fragColor;

void main()
{
    fragColor = Colour;
}
