#version 410 core

// Simple 2D vertex shader for ribbon rendering
layout(location = 0) in vec3 inPosition;

uniform mat4 MVP;
uniform float PointSize;

void main()
{
    gl_Position = MVP * vec4(inPosition, 1.0);
    gl_PointSize = PointSize;
}