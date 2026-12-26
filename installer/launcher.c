#define UNICODE
#define _UNICODE
#include <windows.h>
#include <wchar.h>
#include <stdio.h>
int WINAPI wWinMain(HINSTANCE h,HINSTANCE prev,PWSTR args,int show){
    wchar_t root[32768],exe[32768],script[32768],cmd[32768];
    DWORD n=GetModuleFileNameW(NULL,root,32768);
    if(!n||n>=32768)return 1;
    wchar_t *last=wcsrchr(root,L'\\');if(!last)return 1;*last=0;
    if(swprintf_s(exe,32768,L"%ls\\runtime\\pythonw.exe",root)<0||
       swprintf_s(script,32768,L"%ls\\app\\bootstrap.py",root)<0)return 1;
    BOOL test=(args && wcscmp(args,L"--self-test")==0);
    if(swprintf_s(cmd,32768,L"\"%ls\" \"%ls\"%ls",exe,script,test?L" --self-test":L"")<0)return 1;
    STARTUPINFOW si={0};si.cb=sizeof(si);PROCESS_INFORMATION pi={0};
    if(!CreateProcessW(exe,cmd,NULL,NULL,FALSE,CREATE_NO_WINDOW,NULL,root,&si,&pi)){
        if(!test)MessageBoxW(NULL,L"Revelatio could not start. Please reinstall using the official installer.",L"Revelatio",MB_OK|MB_ICONERROR);
        return 1;
    }
    CloseHandle(pi.hThread);
    DWORD wait=WaitForSingleObject(pi.hProcess,test?INFINITE:3500),code=0;
    if(wait==WAIT_OBJECT_0)GetExitCodeProcess(pi.hProcess,&code);
    CloseHandle(pi.hProcess);
    if(code && !test)MessageBoxW(NULL,L"Revelatio failed to open. Check the launch.log file in your local RevelatioDesktop folder.",L"Revelatio",MB_OK|MB_ICONERROR);
    return (int)code;
}
