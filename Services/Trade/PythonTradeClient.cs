using System;
using System.Diagnostics;
using System.IO;
using System.Linq;
using System.Text.Json;
using PoE2Inspector.Domain;
using PoE2Inspector.Services.Logging;

namespace PoE2Inspector.Services.Trade;

public class PythonTradeClient
{
    private readonly ILogService _log;
    private readonly string _pythonScriptPath;
    
    public PythonTradeClient(ILogService log)
    {
        _log = log;
        var basePath = AppDomain.CurrentDomain.BaseDirectory;
        _pythonScriptPath = Path.Combine(basePath, "Services", "Trade", "python_api");
    }
    
    public string? GetTradeUrl(Item item)
    {
        try
        {
            var pythonExe = "python";
            var scriptPath = Path.Combine(_pythonScriptPath, "trade_client_wrapper.py");
            
            var itemJson = JsonSerializer.Serialize(new
            {
                name = item.Name,
                base_type = item.BaseType,
                rarity = item.Rarity,
                item_level = item.ItemLevel,
                quality = (int?)null,
                sockets = (int?)null,
                corrupted = false,
                explicit_mods = item.ExplicitMods.Select(m => m.RawText).ToList(),
                implicit_mods = item.ImplicitMods.Select(m => m.RawText).ToList()
            });
            
            _log.Info($"Calling Python with item: {item.Name}");
            _log.Info($"ExplicitMods count: {item.ExplicitMods.Count}");
            _log.Info($"ImplicitMods count: {item.ImplicitMods.Count}");
            foreach (var mod in item.ExplicitMods)
            {
                _log.Info($"  Explicit: {mod.RawText}");
            }
            foreach (var mod in item.ImplicitMods)
            {
                _log.Info($"  Implicit: {mod.RawText}");
            }
            _log.Info($"Item JSON: {itemJson}");
            
            var processInfo = new ProcessStartInfo
            {
                FileName = pythonExe,
                Arguments = $"\"{scriptPath}\" \"{itemJson.Replace("\"", "\\\"")}\"",
                RedirectStandardOutput = true,
                RedirectStandardError = true,
                UseShellExecute = false,
                CreateNoWindow = true,
                WorkingDirectory = _pythonScriptPath
            };
            
            _log.Info($"Python command: {processInfo.FileName} {processInfo.Arguments}");
            
            using var process = Process.Start(processInfo);
            if (process == null)
            {
                _log.Error("Failed to start Python process");
                return null;
            }
            
            var output = process.StandardOutput.ReadToEnd();
            var error = process.StandardError.ReadToEnd();
            process.WaitForExit();
            
            _log.Info($"Python exit code: {process.ExitCode}");
            _log.Info($"Python output: {output}");
            if (!string.IsNullOrEmpty(error))
                _log.Info($"Python stderr: {error}");
            
            if (process.ExitCode != 0)
            {
                _log.Error($"Python script failed: {error}");
                return null;
            }
            
            var result = JsonSerializer.Deserialize<TradeApiResponse>(output, new JsonSerializerOptions
            {
                PropertyNameCaseInsensitive = true
            });
            _log.Info($"Trade URL generated: {result?.Url}");
            return result?.Url;
        }
        catch (Exception ex)
        {
            _log.Error("Error calling Python trade API", ex);
            return null;
        }
    }
    
    private class TradeApiResponse
    {
        public string? Url { get; set; }
        public int Total { get; set; }
    }
}
