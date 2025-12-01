using System;
using System.Diagnostics;
using System.IO;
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
                quality = (int?)null,  // Not available in Item model yet
                sockets = (int?)null,  // Not available in Item model yet
                corrupted = false      // Not available in Item model yet
            });
            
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
            
            using var process = Process.Start(processInfo);
            if (process == null)
            {
                _log.Error("Failed to start Python process");
                return null;
            }
            
            var output = process.StandardOutput.ReadToEnd();
            var error = process.StandardError.ReadToEnd();
            process.WaitForExit();
            
            if (process.ExitCode != 0)
            {
                _log.Error($"Python script failed: {error}");
                return null;
            }
            
            var result = JsonSerializer.Deserialize<TradeApiResponse>(output);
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
