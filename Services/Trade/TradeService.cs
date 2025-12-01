using System;
using System.Diagnostics;
using PoE2Inspector.Domain;
using PoE2Inspector.Services.Logging;

namespace PoE2Inspector.Services.Trade;

public class TradeService : ITradeService
{
    private readonly ILogService _log;
    private readonly PythonTradeClient _pythonClient;
    private const string BASE_URL = "https://www.pathofexile.com/trade2/search/poe2/Rise%20of%20the%20Abyssal";

    public TradeService(ILogService log)
    {
        _log = log;
        _pythonClient = new PythonTradeClient(log);
    }

    public string BuildTradeUrl(Item item)
    {
        var url = _pythonClient.GetTradeUrl(item);
        
        if (!string.IsNullOrEmpty(url))
        {
            _log.Info($"Got trade URL from Python API: {url}");
            return url;
        }
        
        _log.Warn("Python API failed, using fallback URL");
        return BASE_URL;
    }

    public void OpenTradeSearch(Item item)
    {
        try
        {
            var url = BuildTradeUrl(item);
            
            Process.Start(new ProcessStartInfo
            {
                FileName = url,
                UseShellExecute = true
            });
            _log.Info($"Opened trade search for item: {item.Name ?? item.BaseType}");
        }
        catch (Exception ex)
        {
            _log.Error("Failed to open trade search", ex);
        }
    }
}
